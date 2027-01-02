---
title: "SMIME::JA(3)"
name: "smime-ja"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime-ja/"
description: "Crypt::SMIME::JA – S/MIMEの署名、検証、暗号化、復号"
---

<p>Crypt::SMIME::JA – S/MIMEの署名、検証、暗号化、復号</p> <h2>概要</h2>
<pre>  use Crypt::SMIME;
  my $plain = &lt;&lt;'EOF';
  From: alice@example.org
  To: bob@example.com
  Subject: Crypt::SMIME test
  This is a test mail. Please ignore...
  EOF
  my $smime = Crypt::SMIME-&gt;new();
  $smime-&gt;setPrivateKey($privkey, $crt);
  # $smime-&gt;setPublicKey([$icacert]); # if need be.
  my $signed = $smime-&gt;sign($plain);
  print $signed;
</pre> <h2>説明</h2>
<p>S/MIMEの署名、検証、暗号化、復号を行うクラス。 libcrypto (&lt;http://www.openssl.org&gt;) が必要。</p> <h2>エクスポート</h2>
<p>既定でエクスポートされるシンボルは無いが、次のシンボルはエクスポート可能である。</p>
<dl> 
<dt>&quot;NO_CHECK_CERTIFICATE&quot;</dt> 
<dd>&quot;<b>check()</b>&quot; を参照。</dd> 
<dt>&quot;CRL_CHECK&quot;</dt> 
 
<dt>&quot;CRL_CHECK_ALL&quot;</dt> 
<dd>&quot;<b>setVerifyFlags()</b>&quot; を参照.</dd> 
<dt>&quot;FORMAT_SMIME&quot;</dt> 
 
<dt>&quot;FORMAT_ASN1&quot;</dt> 
 
<dt>&quot;FORMAT_PEM&quot;</dt> 
<dd>&quot;<b>extractCertificates()</b>&quot; を参照。</dd> 
<dt>&quot;:constants&quot;</dt> 
<dd>上記のもの全てをエクスポートする。</dd>
</dl> <h2>メソッド</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  my $smime = Crypt::SMIME-&gt;new();
    </pre> <p>引数無し</p> </dd> 
<dt><b>setPrivateKey()</b></dt> 
<dd> <pre>  $smime-&gt;setPrivateKey($key, $crt);
  $smime-&gt;setPrivateKey($key, $crt, $password);
    </pre> <p>秘密鍵を設定する。ここで設定された秘密鍵は署名と復号の際に用いられる。 ファイル名ではなく、鍵本体を渡す。</p> <p>対応しているフォーマットは PEM のみ。鍵の読み込みに失敗した場合はdieする。</p> </dd> 
<dt><b>setPrivateKeyPkcs12()</b></dt> 
<dd> <pre>  $smime-&gt;setPrivateKeyPkcs12($key, $pkcs12);
  $smime-&gt;setPrivateKeyPkcs12($key, $pkcs12, $password);
    </pre> <p>秘密鍵およびその X.509 証明書を PKCS#12 から読み込んで設定する。秘密鍵は署名と復号の際に用いられる。 読み込みに失敗した場合は die する。</p> </dd> 
<dt><b>setPublicKey()</b></dt> 
<dd> <pre>  $smime-&gt;setPublicKey($crt);
  $smime-&gt;setPublicKey([$crt1, $crt2, ...]);
    </pre> <p>公開鍵を設定する。ここで設定された公開鍵は署名への添付、署名の検証、 そして暗号化の際に用いられる。</p> <p>対応しているフォーマットは PEM のみ。鍵の読み込みに失敗した場合はdieする。</p> </dd> 
<dt><b>setPublicKeyStore()</b></dt> 
<dd> <pre>  $smime-&gt;setPublicKeyStore($path, ...);
    </pre> <p>信頼している証明書 (複数可) が入ったファイルやディレクトリのパス (複数可) を設定する。ここで設定された証明書ストアは、署名の検証の際に用いられる。</p> <p>証明書ストアの読み込みに失敗した場合はdieする。</p> </dd> 
<dt><b>sign()</b></dt> 
<dd> <pre>  $signed_mime = $smime-&gt;sign($raw_mime);
    </pre> <p>署名を行い、MIMEメッセージを返す。可能な署名はクリア署名のみ。</p> <p>&quot;Content-*&quot;, &quot;MIME-*&quot; 及び &quot;Subject&quot; を除いたヘッダは multipartのトップレベルに移される。 &quot;Subject&quot; はS/MIMEを認識できないメーラのために, multipartの トップレベルと保護されるメッセージの両側に配置される。</p> <p>元の MIME メッセージ、秘密鍵、またはその証明書のいずれかが汚染されている (tainted) ならば、署名されたメッセージも汚染される。</p> </dd> 
<dt><b>signonly()</b></dt> 
<dd> <pre>  $sign = $smime-&gt;signonly($prepared_mime);
    </pre> <p>署名の計算を行う。 $sign はBASE64でエンコードされて返る。 $prepared_mime には, &quot;prepareSmimeMessage&quot; で返される値を渡す。</p> <p>元の MIME メッセージ、秘密鍵、またはその証明書のいずれかが汚染されている (tainted) ならば、生成された署名も汚染される。</p> </dd> 
<dt><b>prepareSmimeMessage()</b></dt> 
<dd> <pre>  ($prepared_mime, $outer_header)
      = $smime-&gt;prepareSmimeMessage($source_mime);
    </pre> <p>署名用のメッセージを準備する。 $prepared_mime には署名用に修正されたMIMEメッセージを返す。 $outer_header は、S/MIMEの外側に付与するヘッダを返す。</p> <p>$prepared_mime の本文は$source_mimeと同じ物となるが、 ヘッダに関しては&quot;Content-*&quot;, &quot;MIME-*&quot;, &quot;Subject&quot; を除く全てが 取り除かれる。取り除かれたヘッダは $outer_header に返される。 S/MIMEメッセージを構築する際にはこれをS/MIMEメッセージのヘッダに追加する。 &quot;Subject&quot; ヘッダのみは $prepared_mime と $outer_header の両方に 現れる点に注意。</p> </dd> 
<dt><b>check()</b></dt> 
<dd> <pre>  use Crypt::SMIME qw(:constants);
  $source_mime = $smime-&gt;check($signed_mime);
  $source_mime = $smime-&gt;check($signed_mime, $flags);
    </pre> <p>検証を行う。検証に失敗した場合はその理由と共にdieする。</p> <p>$flags として &quot;Crypt::SMIME::NO_CHECK_CERTIFICATE&quot; オプションを指定した場合には、署名者の証明書チェーンを検証しない。 $flags のデフォルト値は 0 であり、この場合には全ての整合性についての検証を行う。</p> <p>元の S/MIME メッセージ, $flags, 検証時刻 (&quot;setAtTime&quot;), または 公開鍵の少なくとも一つが汚染されている(tainted) ならば、検証されたメッセージも汚染される。</p> </dd> 
<dt><b>encrypt()</b></dt> 
<dd> <pre>  $encrypted_mime = $smime-&gt;encrypt($raw_mime);
  $encrypted_mime = $smime-&gt;encrypt($raw_mime, $cipher);
    </pre> <p>暗号化を行う. 利用している OpenSSL の理解するようなどのような $cipher でも指定できる. デフォルトは &quot;AES-128-CBC&quot; である.</p> <p>&quot;Content-*&quot;, &quot;MIME-*&quot; 及び &quot;Subject&quot; を除いたヘッダは multipartのトップレベルにコピーされる。 &quot;Subject&quot; はS/MIMEを認識できないメーラのために, multipartの トップレベルと保護されるメッセージの両側に配置される。</p> <p>元の MIME メッセージ、または公開鍵の少なくとも一つが汚染されている (tainted) ならば、暗号化されたメッセージも汚染される。</p> </dd> 
<dt><b>decrypt()</b></dt> 
<dd> <pre>  $decrypted_mime = $smime-&gt;decrypt($encrypted_mime);
    </pre> <p>復号を行う。復号に失敗した場合はその理由と共にdieする。</p> <p>元の S/MIME メッセージ、秘密鍵、またはその証明書のいずれかが汚染されている (tainted) ならば、復号されたメッセージも汚染される。</p> </dd> 
<dt><b>isSigned()</b></dt> 
<dd> <pre>  $is_signed = $smime-&gt;isSigned($mime);
    </pre> <p>渡されたMIMEメッセージがS/MIMEで署名されたものなら真を返す。 クリア署名かどうかは問わない。 署名後に暗号化したメッセージを渡した場合は、署名が直接見えない為、 偽を返す事に注意。</p> </dd> 
<dt><b>isEncrypted()</b></dt> 
<dd> <pre>  $is_encrypted = $smime-&gt;isEncrypted($mime);
    </pre> <p>渡されたMIMEメッセージがS/MIMEで暗号化されたものなら真を返す。 暗号化後に署名したメッセージを渡した場合は、暗号文が直接見えない為、 偽を返す事に注意。</p> </dd> 
<dt><b>setAtTime()</b></dt> 
<dd> <pre>  $yesterday = time - (60*60*24);
  $smime-&gt;setAtTime($yesterday);
    </pre> <p>検証時に用いる時刻を設定する。デフォルトは現在時刻。 UNIX epoch 形式でなければならない。</p> </dd> 
<dt><b>setVerifyFlags()</b></dt> 
<dd> <pre>  $smime-&gt;setVerifyFlags(C&lt;Crypt::SMIME::CRL_CHECK&gt;);
    </pre> <p>検証時に用いるフラグを設定する. &quot;Crypt::SMIME::CRL_CHECK&quot; 署名者の証明書の CRL を検証する. &quot;Crypt::SMIME::CRL_CHECK_ALL&quot; 証明書チェイン全体の CRL を検証する. 必要な CRL が存在しない場合は検証に失敗する.</p> </dd>
</dl> <h2>関数</h2>
<dl> 
<dt><b>extractCertificates()</b></dt> 
<dd> <pre>  use Crypt::SMIME qw(:constants);
  @certs = @{Crypt::SMIME::extractCertificates($data)};
  @certs = @{Crypt::SMIME::extractCertificates($data, FORMAT_SMIME)};
    </pre> <p>&lt;S/MIMEメッセージまたはPKCS#7オブジェクトに含まれるX.509証明書 (や証明書失効リスト) をすべて取得する。 オプションの $type パラメータでデータの種類を指定できる。 &quot;Crypt::SMIME::FORMAT_SMIME&quot; (初期値) はS/MIMEメッセージ、 &quot;Crypt::SMIME::FORMAT_ASN1&quot;はバイナリ形式、 &quot;Crypt::SMIME::FORMAT_PEM&quot;はPEM形式。</p> </dd> 
<dt><b>getSigners()</b></dt> 
<dd> <pre>  @certs = @{Crypt::SMIME::getSigners($data)};
  @certs = @{Crypt::SMIME::getSigners($data, $type)};
    </pre> <p>S/MIMEメッセージまたはPKCS#7オブジェクトに含まれる、署名者の X.509証明書を取得する。オプションの$typeパラメータでデータの種類を指定できる。</p> <p>この関数が返す公開鍵は検証されていないことに注意。 公開鍵が有効であることを確かめるにはcheck()を実行すること。</p> </dd> 
<dt><b>getCapabilities()</b></dt> 
<dd> <pre>  @caps = @{Crypt::SMIME::getCapabilities($data)};
  @caps = @{Crypt::SMIME::getCapabilities($data, $type)};
    </pre> <p>S/MIME メッセージもしくは PKCS#7 オブジェクトに含まれる S/MIME Capabilities を取得する. オプションの $type パラメータでデータの種類を指定できる.</p> <p>これには暗号およびハッシュの両方のアルゴリズムが含まれる.</p> </dd>
</dl> <h2>著者</h2>
<p>Copyright 2006-2014 YMIRLINK Inc. All Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself</p>
<p>Bug reports and comments to: tl@tripletail.jp</p>
