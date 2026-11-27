class Clipper:
    INSIDE = 0  # 0000
    LEFT = 1    # 0001
    RIGHT = 2   # 0010
    BOTTOM = 4  # 0100
    TOP = 8     # 1000

    @classmethod
    def _compute_outcode(cls, x, y, xmin, ymin, xmax, ymax):
        code = cls.INSIDE
        if x < xmin:
            code |= cls.LEFT
        elif x > xmax:
            code |= cls.RIGHT
        if y < ymin:
            code |= cls.BOTTOM
        elif y > ymax:
            code |= cls.TOP
        return code

    @classmethod
    def clip_line(cls, x1, y1, x2, y2, artboard_rect):
        """Memotong garis (x1,y1)-(x2,y2) berdasarkan batas artboard [xmin, ymin, xmax, ymax]"""
        xmin, ymin, xmax, ymax = artboard_rect
        if xmin > xmax:
            xmin, xmax = xmax, xmin
        if ymin > ymax:
            ymin, ymax = ymax, ymin

        dx = x2 - x1
        dy = y2 - y1

        p = (-dx, dx, -dy, dy)
        q = (x1 - xmin, xmax - x1, y1 - ymin, ymax - y1)

        if dx == 0 and (x1 < xmin or x1 > xmax):
            return None
        if dy == 0 and (y1 < ymin or y1 > ymax):
            return None

        t_enter = 0.0
        t_exit = 1.0

        for p_value, q_value in zip(p, q):
            if p_value == 0:
                if q_value < 0:
                    return None
                continue

            t = q_value / p_value
            if p_value < 0:
                if t > t_exit:
                    return None
                if t > t_enter:
                    t_enter = t
            else:
                if t < t_enter:
                    return None
                if t < t_exit:
                    t_exit = t

        if t_enter > t_exit:
            return None

        cx1 = x1 + t_enter * dx
        cy1 = y1 + t_enter * dy
        cx2 = x1 + t_exit * dx
        cy2 = y1 + t_exit * dy
        return cx1, cy1, cx2, cy2
