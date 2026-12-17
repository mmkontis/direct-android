package co.local.dminbox;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.widget.Toast;

public final class LaunchActivity extends Activity {
    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        try {
            // Fixed destination. Never forward a caller's intent, URI or extras.
            startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("instagram://direct-inbox"))
                    .setPackage("com.instagram.android")
                    .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        } catch (ActivityNotFoundException | SecurityException unavailable) {
            Toast.makeText(this, "Open or update Instagram to use DM Inbox.", Toast.LENGTH_LONG).show();
        } finally {
            finish();
        }
    }
}
