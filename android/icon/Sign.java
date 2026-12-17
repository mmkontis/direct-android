import com.android.apksig.ApkSigner;
import com.android.apksig.util.DataSources;
import java.security.*;
import java.security.cert.X509Certificate;
import java.nio.file.*;
import java.nio.ByteBuffer;
import java.util.*;
import java.io.File;
class Sign {
 public static void main(String[] args)throws Exception {
    Path keydir=Path.of(System.getProperty("user.home"),".android","local-inbox-navigation");
    char[] pass=Files.readString(keydir.resolve("local.pass")).trim().toCharArray();
    var store=KeyStore.getInstance(keydir.resolve("local.p12").toFile(),pass);
    var signer=new ApkSigner.SignerConfig.Builder("local",(PrivateKey)store.getKey("local",pass),List.of((X509Certificate)store.getCertificate("local"))).build();
    Arrays.fill(pass,'\0');
    byte[] data=System.in.readAllBytes();
    new ApkSigner.Builder(List.of(signer)).setInputApk(DataSources.asDataSource(ByteBuffer.wrap(data)))
        .setOutputApk(new File(args[0])).setV1SigningEnabled(false).setV2SigningEnabled(true)
        .setV3SigningEnabled(true).setV4SigningEnabled(false).build().sign();
 }
}
