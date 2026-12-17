package co.local.dminbox;
final class LayoutTest {
    public static void main(String[] args) {
        assert Layout.mode(true,true,false,true) == Layout.Mode.INBOX;
        assert Layout.mode(true,false,true,false) == Layout.Mode.AWAY;
        assert Layout.mode(false,false,false,false) == Layout.Mode.NONE;
        assert Layout.mode(true,true,false,false) == Layout.Mode.NONE;
        assert Layout.mode(true,true,true,true) == Layout.Mode.NONE;
        assert Layout.card(1080,439,276,405);
        assert !Layout.card(1080,439,1080,405);
        assert Layout.tray(1080,439,1080,4,false,true);
        assert !Layout.tray(1080,166,1080,4,false,true);
        assert !Layout.tray(1080,214,1080,0,true,true);
        assert !Layout.tray(1080,439,1080,4,true,true);
        assert !Layout.tray(1080,439,1080,4,false,false);
        assert !Layout.tray(1080,439,1080,0,false,true);
        System.out.println("13 layout assertions passed");
    }
}
