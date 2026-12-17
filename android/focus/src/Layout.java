package co.local.dminbox;

// Pure layout rules. A row of large, narrow cards is distinct from filter chips and chats.
final class Layout {
    enum Mode { NONE, INBOX, AWAY }
    static Mode mode(boolean hasBar, boolean dmSelected, boolean otherSelected, boolean inboxTitle) {
        if (!hasBar) return Mode.NONE;
        if (dmSelected && !otherSelected && inboxTitle) return Mode.INBOX;
        if (!dmSelected && otherSelected) return Mode.AWAY;
        return Mode.NONE;
    }
    static boolean tray(int width, int height, int rowWidth, int cards, boolean clickable, boolean nearTop) {
        return width > 0 && !clickable && nearTop && cards >= 2 && rowWidth >= width * .92
            && height >= width * .24 && height <= width * .56;
    }
    static boolean card(int width, int parentHeight, int w, int h) {
        return w >= width * .12 && w <= width * .40 && h >= parentHeight * .68;
    }
}
