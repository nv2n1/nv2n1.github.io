---
title: "Crypt::PK::RSA(3)"
name: "crypt-pk-rsa"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-rsa/"
description: "Crypt::PK::RSA – Public key cryptography based on RSA"
---

<p>Crypt::PK::RSA – Public key cryptography based on RSA</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 my $message = 'hello world';
 my $private_key = Crypt::PK::RSA-&gt;new();
 $private_key-&gt;generate_key(256, 65537);
 my $public_der = $private_key-&gt;export_key_der('public');
 my $public_key = Crypt::PK::RSA-&gt;new(\$public_der);
 my $ciphertext = $public_key-&gt;encrypt($message);
 my $plaintext = $private_key-&gt;decrypt($ciphertext);
 my $signature = $private_key-&gt;sign_message($message, 'SHA256');
 $public_key-&gt;verify_message($signature, $message, 'SHA256') or die "ERROR";
 my $private_der = $private_key-&gt;export_key_der('private');
 my $private_pem = $private_key-&gt;export_key_pem('private');
 my $public_pem = $public_key-&gt;export_key_pem('public');</code></pre><h2>DESCRIPTION</h2>
<p>The module provides a full featured RSA implementation.</p>
<p>Legacy function-style wrappers still exist in code for backwards compatibility, but they are intentionally undocumented.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $source = Crypt::PK::RSA-&gt;new();
  $source-&gt;generate_key(256, 65537);
  my $public_der = $source-&gt;export_key_der('public');
  my $pub = Crypt::PK::RSA-&gt;new(\$public_der);
  my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
  my $priv = Crypt::PK::RSA-&gt;new(\$private_pem, 'secret');
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Uses the bundled &quot;chacha20&quot; PRNG via libtomcrypt's &quot;rng_make_prng&quot;. Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key($size, $e);
 # $size .. [integer] key size: 128-512 bytes (DEFAULT is 256)
 # $e ..... [integer] exponent: 3, 17, 257 or 65537 (DEFAULT is 65537)
</pre>
<p>The $size and $e arguments use Perl's usual numeric-to-integer coercion before reaching the XS layer. Pass exact integers; values like 10.9 or &quot;1e2&quot; are coerced rather than rejected.</p> <h3>import_key</h3>
<p>Loads private or public key in DER or PEM format.</p>

<pre>  my $source = Crypt::PK::RSA-&gt;new();
  $source-&gt;generate_key(256, 65537);
  my $public_der = $source-&gt;export_key_der('public');
  my $pub = Crypt::PK::RSA-&gt;new();
  $pub-&gt;import_key(\$public_der);
  my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
  my $priv = Crypt::PK::RSA-&gt;new();
  $priv-&gt;import_key(\$private_pem, 'secret');
</pre>
<p>The same method also accepts filenames instead of buffers.</p>
<p>Loading private or public keys from a Perl HASH:</p>

<pre> $pk-&gt;import_key($hashref);
 # the $hashref is either a key exported via key2hash
 $pk-&gt;import_key({
   e  =&gt; &quot;10001&quot;, #public exponent
   d  =&gt; &quot;9ED5C3D3F866E06957CA0E9478A273C39BBDA4EEAC5B...&quot;, #private exponent
   N  =&gt; &quot;D0A5CCCAE03DF9C2F5C4C8C0CE840D62CDE279990DC6...&quot;, #modulus
   p  =&gt; &quot;D3EF0028FFAB508E2773C659E428A80FB0E9211346B4...&quot;, #p factor of N
   q  =&gt; &quot;FC07E46B163CAB6A83B8E467D169534B2077DCDEECAE...&quot;, #q factor of N
   qP =&gt; &quot;88C6D406F833DF73C8B734548E0385261AD51F4187CF...&quot;, #1/q mod p CRT param
   dP =&gt; &quot;486F142FEF0A1F53269AC43D2EE4D263E2841B60DA36...&quot;, #d mod (p - 1) CRT param
   dQ =&gt; &quot;4597284B2968B72C4212DB7E8F24360B987B80514DA9...&quot;, #d mod (q - 1) CRT param
 });
 # or a hash with items corresponding to JWK (JSON Web Key)
 $pk-&gt;import_key({
   kty =&gt; &quot;RSA&quot;,
   n   =&gt; &quot;0vx7agoebGcQSuuPiLJXZpt...eZu0fM4lFd2NcRwr3XPksINHaQ-G_xBniIqbw0Ls1jF44-csFCur-kEgU8awapJzKnqDKgw&quot;,
   e   =&gt; &quot;AQAB&quot;,
   d   =&gt; &quot;X4cTteJY_gn4FYPsXB8rdXi...FLN5EEaG6RoVH-HLKD9Mdx5ooGURknhnrRwUkC7h5fJLMWbFAKLWY2v7B6NqSzUvx0_YSf&quot;,
   p   =&gt; &quot;83i-7IvMGXoMXCskv73TKr8...Z27zvoj6pbUQyLPBQxtPnwD20-60eTmD2ujMt5PoMrm8RmNhVWtjjMmMjOpSicFHjXOuVI&quot;,
   q   =&gt; &quot;3dfOR9cuYq-0S-mkFLzgItg...q3hWeMuG0ouqnb3obLyuqjVZQ1dIrdgTnCdYzBcOW5r37AFXjift_NGiovonzhKpoVVS78&quot;,
   dp  =&gt; &quot;G4sPXkc6Ya9y8oJW9_ILj4...zi_H7TkS8x5SdX3oE0oiYwxIiemTAu0UOa5pgFGyJ4c8t2VF40XRugKTP8akhFo5tA77Qe&quot;,
   dq  =&gt; &quot;s9lAH9fggBsoFR8Oac2R_E...T2kGOhvIllTE1efA6huUvMfBcpn8lqW6vzzYY5SSF7pMd_agI3G8IbpBUb0JiraRNUfLhc&quot;,
   qi  =&gt; &quot;GyM_p6JrXySiz1toFgKbWV...4ypu9bMWx3QJBfm0FoYzUIZEVEcOqwmRN81oDAaaBk0KWGDjJHDdDmFW3AN7I-pux_mHZG&quot;,
 });
</pre>
<p>Supported key formats:</p>

<pre> # all formats can be loaded from a file
 my $pk = Crypt::PK::RSA-&gt;new($filename);
 # or from a buffer containing the key
 my $pk = Crypt::PK::RSA-&gt;new(\$buffer_with_key);
</pre>
<ul> <li>RSA public keys  <pre> -----BEGIN PUBLIC KEY-----
 MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDHlYKg9DeHB3/dY1D9WCyJTnl5
 vEzAXpUOL9tDtdPUl96brIbbdMLooO1hKjsq98kLs1q4vOn/pxvzk0BRwhiu7Vvb
 VUjAn/2HHDDL0U1utqqlMJhaffeLI3HEq5o/lSMFY7sSkZU/E4YX1yqAN0SE7xfK
 B2uzcNq60sMIfp6siQIDAQAB
 -----END PUBLIC KEY-----
    </pre> </li> <li>RSA private keys  <pre> -----BEGIN RSA PRIVATE KEY-----
 MIICXQIBAAKBgQDHlYKg9DeHB3/dY1D9WCyJTnl5vEzAXpUOL9tDtdPUl96brIbb
 dMLooO1hKjsq98kLs1q4vOn/pxvzk0BRwhiu7VvbVUjAn/2HHDDL0U1utqqlMJha
 ffeLI3HEq5o/lSMFY7sSkZU/E4YX1yqAN0SE7xfKB2uzcNq60sMIfp6siQIDAQAB
 AoGBAI5+GgNcGQDYw9uF+t7FwxZM5sGZRJrbbEPyuvL+sDxKKW6voKCyHi4EJzaF
 9jRZMDqgVJcsmUwjPPuMGBHHJ+MI5Zb3L0jbZkyx8u+U5gf88oy9eZmfGOjmHcMB
 oCgzyoLmJETuyADg2onLanuY3jggFb3tq/jimKjO8xM2R6zhAkEA7uXWWyJI9cCN
 zrVt5R5v6oosjZ4r5VILGMqBRLrzfTvH+WDMK6Rl/2MHE+YDeLajzunaM8qY2456
 GTYEXQsIdQJBANXfMEtXocSdPtoVj3ME8Do/0r+ApgTdcDPCwXOzkmkEJW/UFMSn
 b8CYF5G6sZQN9L5z3s2nvi55PaFV8Q0LMUUCQBh9GvIQm6YFbQPpeTBpZFOIgnSp
 6BoDxPtvlryy5U7LF/6qO4OlwIbjYdBaXbS8FCKbujBg7jZjboSzEtNu1BkCQDGT
 w0Yz0jQZn3A+fzpScr2N/fSWheWqz0+wXdfMUKw3YdZCe236wlUK7KvDc1a2xX1A
 ru1NbTCoujikC3TSm2ECQQDKQshchJlZJmFv9vCFQlGCA/EX+4406xvOOiixbPYC
 pIB4Ee2cmvEdAqSaOjrvgs5zvaCCFBO0MecPStCAxUX6
 -----END RSA PRIVATE KEY-----
    </pre> </li> <li>RSA private keys in password protected PEM format  <pre> -----BEGIN RSA PRIVATE KEY-----
 Proc-Type: 4,ENCRYPTED
 DEK-Info: DES-EDE3-CBC,4D697440FF5AEF18
 C09H49Gn99o8b8O2r4+Hqao4r3udvC+QSSfsk20sXatyuZSEmbhyqKAB+13NRj+3
 KIsRTqnL9VkeibIGgLHuekOFKAqeSVZ0PmR4bGWEFxUPAYUvg9N9pIa6hGtNZG+y
 TEpOAfFITb1pbHQhp3j8y7qmKc5kY5LrZSFE8WwA24NTG773E07wJgRxKDkXNGOl
 kki6oYArNEps0DdtHFxzgdRg0+yaotXuFJRuC5V4YzKGG/oSRcgYyXKTwCndb3xt
 aHgI2WprQAPg+qOpLABzoi7bEjCqbHWrwkvnAngylbim2Uyvw1e1xKnzlgIHU7pv
 e/J+s00pTItfqW1IpY2mh4C9nkfkfVKBKaAv7jO0s6aPySATqsdlrzv2kpF6Ub4J
 kgaZDOfZ4K3qkyAYVLWcQeDqg4glv9Ah2J05bTm4qrIMmthYnThyQlGvcjUfCMXs
 0t+mEQbsRY7xKt0o6HzzvQlJ+JsFlLORoslAubJX9iLqpEdnlrj1lD9bo6uIClZ5
 5+aoLcAyz1D4OsauuP5i8VFu+Is+QG4SN/vHVuArjkqi3VpLwSAjNDY+KWbq042l
 CqlM2mwm6FIGUZQFxiLHJD7WDmk1xmae++m+XG9CEDTfrUQ5v+l0O6BTrl80XUfU
 w3gzAWbSjz3UK0FpKeABVFPE9fjNP9fTcS6qL5YJWBPflwxCAbVgsBOW4bOMpDGK
 BJDQTeShWn4BlYCe/vgThI9ERdgZhRz4NcFeDgVA/CqQzVqptvz4PSqH46fqUN2n
 4PtJgKE5cASYUBuAjlD71FecSVVM/OTzL1uxYzXBilzvVn2vSHgo9g==
 -----END RSA PRIVATE KEY-----
    </pre> </li> <li>PKCS#8 encoded private keys  <pre> -----BEGIN PRIVATE KEY-----
 MIICdgIBADANBgkqhkiG9w0BAQEFAASCAmAwggJcAgEAAoGBANPN17xW4EkH5PXG
 1i/i3rE1EXFcCHyxmz95VRBDs1p3MuYf9mxntbfYAmuzS3KrRWh3IyX/Eh80N/v9
 OXPlwZbVqSTX+L3pCEJtRtsWn0zmswGThjMZiwle0oWuap63L35F1QN8EDaSPSBC
 yGELNRr6rwVYq0w5b+LOcaCZ+/H1AgMBAAECgYEApfu3aGpww+rC3HUhX0+ckyTy
 cXLdV9LbxidwqRlVEb0+DyfXNucjelp2sy5EHy3na9GJovo8mmWSxhCRGKliRkQ6
 XgrEMZdCSaWI2AazuHAGlUJRFEVkvdla3AuBAn6y0YdDp/3kbg0yahmKyD8Gq74z
 nUYbDL3R5JtR2Ad/KlUCQQDvSEICTHbO/BF7hVmlKRYZSNHKEPrv8X/OlppS14Kv
 QRwc+CZ5+l6T1Y+l5cHJQUXrXZoWS1K741TXdUhjjUd7AkEA4pod804Ex8sttdWi
 pHMfeyj+IbPAk5XnBc91jT7AYIeL8ccjtfl99xhMsGFaxrh3wA/4SGEvwzWkbxcq
 H8G5TwJAKNG+0P2SVwURRm0dOdukdXPCtiHnbP9Zujhe4zr4hEUrMpXymmRntfh8
 pORpBpgoAVraams3Fe5WDttnGfSD+QJAOOC6V9HjfUrQhG3FT0XeRwm5EDiQQ/tC
 a8DxHqz7mL8tL1ju68ReC+G7jiJBqNOwqzLW/UP3uyYByiikWChGHQJAHUau7jIM
 45ErO096n94Vh95p76ANxOroWszOt39TyvJOykIfoPwFagLrBWV9Jjos2/D54KE+
 fyoy4t3yHT+/nw==
 -----END PRIVATE KEY-----
    </pre> </li> <li>PKCS#8 encrypted private keys - password protected keys (supported since: CryptX-0.062)  <pre> -----BEGIN ENCRYPTED PRIVATE KEY-----
 MIICojAcBgoqhkiG9w0BDAEDMA4ECCQk+Rr1yzzcAgIIAASCAoD/mgpUFjxxM/Ty
 Yt+NeT0Fo4echgoGksqs6+rYhO16oshG664emZfkuNoFGGzJ38X6GVuqIXhlPnYQ
 biKvL37dN/KnoGytFHq9Wnk8dDwjGHPtwajhW5WuIV3NuhW/AO1PF/cRZKFjWrPt
 NWY5CrpfH6t6zojoe+5uyXpH29lQy4OqvSRdPIt/12UcB+tzV7XzSWEuXh8HAi8a
 sYUu6tuCFnq4GrD2ffM4KWFmL5GqBAwN6m0KkyrNni9XT+RaA6zEhv/lVcwg2esa
 4/EzRs0ixzzZDKaml8oCMl9RHtFAbQmdlfV7Ip4rGK9BwY6UFiDMIVru6HynOVQK
 vvZ+j//bgO+3ubrv7psX+vC9Fy/MoH2Tc7MIwDN/QVTciPZlzjWBnBNxMfeFKtEn
 d7NFiapgfLuRQIiDTMrW/clcqvO54NphxhrcgUEoxos4twKZARntqPZHtf8nEM2x
 2sEF5kI65aEF/5Yy16qvP0vZAA2B1kcIdXZ8XLZCp4c3olhkIrmgUpo1gyFXdCoC
 7dT5Cz7/YLkq5hkcFrtp4V9BZMR24fSttc4p24N5xuZ+JneGnGkLX6B+nJAtm9vw
 bZA6P+23GI0qeMzL3HJXwCOTSsWfm/H9W5+2Zmw851aAmE+pZLni/pk3e3iNSWgs
 946x/doA5O0uCFsU7oxme+WAIp2SjhxGoe808Lf1CCFMPboFi1O/E0NsX8SIEX+i
 U+UHi4kxZqVkr3Q5SB/9kiSv8K1bE787yueQOT/dsTYYaMsjAbkEZo0o/47F32T6
 A2ioXHOV/pr5zNHqE5tL+qKEcLYbAUF1O+WvmdqYz+vHQjRQBatAqTmncvLDYr/j
 1HPwZX2d
 -----END ENCRYPTED PRIVATE KEY-----
    </pre> </li> <li>RSA public key from X509 certificate  <pre> -----BEGIN CERTIFICATE-----
 MIIC8zCCAdugAwIBAgIJAPi+LvMU3uGWMA0GCSqGSIb3DQEBCwUAMBAxDjAMBgNV
 BAMMBXBva3VzMB4XDTE3MDcxNDE0MTAyMFoXDTIwMDQwOTE0MTAyMFowEDEOMAwG
 A1UEAwwFcG9rdXMwggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQDCQima
 SUIMIdz5uVevzcScbcj06xs1OLaFKUoPJ8v+xP6Ut61BQhAvc8GYuw2uRx223hZC
 r3HYLfSdWIfmOIAtlL8cPYPVoSivJtpSGE6fBG1tlBjVgXWRmJGR/oxx6Y5QDwcB
 Q4GZKga8TtHQoY5idZuatYOFZGfMIcIUC0Uoda+YSypnw7A90F/JvlpcTUh3Fnem
 VinqEA6XOegU9dCZk/29sXqauBjbdGihh8DvpklOhY16eQoiR3909AywQ0KUmI+R
 Sa9E8oIsmUDetFuXEvana+sD3y42tU+cd2nhBPRETbSXPcum0B3uF4yKgweuJy5D
 cvtVQIFVkkh4+AWNAgMBAAGjUDBOMB0GA1UdDgQWBBSS6V5PVGyN92NoB0AVLcOb
 pzR3SzAfBgNVHSMEGDAWgBSS6V5PVGyN92NoB0AVLcObpzR3SzAMBgNVHRMEBTAD
 AQH/MA0GCSqGSIb3DQEBCwUAA4IBAQBIszrBjoJ39axsS6Btbvwvo8vAmgiSWsav
 7AmjXOAwknHPaCcDmrdOys5POD0DNRwNeRsnxFiZ/UL8Vmj2JGDLgAw+/v32MwfX
 Ig7m+oIbO8KqDzlYvS5kd3suJ5C21hHy1/JUtfofZLovZH7ZRzhTAoRvCYaodW90
 2o8ZqmyCdcXPzjFmoJ2xYzs/Sf8/E1cHfb+4HjOpeRnKxDvG0gwWzcsXpUrw2pNO
 Oztj6Rd0THNrf/anIeYVtAHX4aqZA8Kbv2TyJd+9g78usFw1cn+8vfmilm6Pn0DQ
 a+I5GyGd7BJI8wYuWqIStzvrJHbQQaNrSk7hgjWYiYlcsPh6w2QP
 -----END CERTIFICATE-----
    </pre> </li> <li>SSH public RSA keys  <pre> ssh-rsa AAAAB3NzaC1yc2EAAAADAQA...6mdYs5iJNGu/ltUdc=
    </pre> </li> <li>SSH public RSA keys (RFC-4716 format)  <pre> ---- BEGIN SSH2 PUBLIC KEY ----
 Comment: &quot;768-bit RSA, converted from OpenSSH&quot;
 AAAAB3NzaC1yc2EAAAADAQABAAAAYQDYebeGQFCnlQiNRE7r9UEbjr+DQMTdw1ZHGB2w6x
 D/DzKem8761GdCpqsLrGaw2D7aSIoP1B5Sz870YoVWHn6Ao7Hvm17V3Kxfn4B01GNQTM5+
 L26mdYs5iJNGu/ltUdc=
 ---- END SSH2 PUBLIC KEY ----
    </pre> </li> <li>RSA private keys in JSON Web Key (JWK) format <p>See &lt;https://www.rfc-editor.org/rfc/rfc7517&gt;</p>  <pre> {
   &quot;kty&quot;:&quot;RSA&quot;,
   &quot;n&quot;:&quot;0vx7agoebGcQSuuPiLJXZpt...eZu0fM4lFd2NcRwr3XPksINHaQ-G_xBniIqbw0Ls1jF44-csFCur-kEgU8awapJzKnqDKgw&quot;,
   &quot;e&quot;:&quot;AQAB&quot;,
   &quot;d&quot;:&quot;X4cTteJY_gn4FYPsXB8rdXi...FLN5EEaG6RoVH-HLKD9Mdx5ooGURknhnrRwUkC7h5fJLMWbFAKLWY2v7B6NqSzUvx0_YSf&quot;,
   &quot;p&quot;:&quot;83i-7IvMGXoMXCskv73TKr8...Z27zvoj6pbUQyLPBQxtPnwD20-60eTmD2ujMt5PoMrm8RmNhVWtjjMmMjOpSicFHjXOuVI&quot;,
   &quot;q&quot;:&quot;3dfOR9cuYq-0S-mkFLzgItg...q3hWeMuG0ouqnb3obLyuqjVZQ1dIrdgTnCdYzBcOW5r37AFXjift_NGiovonzhKpoVVS78&quot;,
   &quot;dp&quot;:&quot;G4sPXkc6Ya9y8oJW9_ILj4...zi_H7TkS8x5SdX3oE0oiYwxIiemTAu0UOa5pgFGyJ4c8t2VF40XRugKTP8akhFo5tA77Qe&quot;,
   &quot;dq&quot;:&quot;s9lAH9fggBsoFR8Oac2R_E...T2kGOhvIllTE1efA6huUvMfBcpn8lqW6vzzYY5SSF7pMd_agI3G8IbpBUb0JiraRNUfLhc&quot;,
   &quot;qi&quot;:&quot;GyM_p6JrXySiz1toFgKbWV...4ypu9bMWx3QJBfm0FoYzUIZEVEcOqwmRN81oDAaaBk0KWGDjJHDdDmFW3AN7I-pux_mHZG&quot;,
 }
    </pre> <p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> </li> <li>RSA public keys in JSON Web Key (JWK) format  <pre> {
   &quot;kty&quot;:&quot;RSA&quot;,
   &quot;n&quot;: &quot;0vx7agoebGcQSuuPiLJXZp...tN9nndrQmbXEps2aiAFbWhM78LhWx4cbbfAAtVT86zwu1RK7aPFFxuhDR1L6tSoc_BJECP&quot;,
   &quot;e&quot;:&quot;AQAB&quot;,
 }
    </pre> <p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> </li>
</ul> <h3>export_key_der</h3>
<p>Returns the key as a binary DER-encoded string.</p>

<pre> my $private_der = $pk-&gt;export_key_der('private');
 #or
 my $public_der = $pk-&gt;export_key_der('public');
</pre> <h3>export_key_pem</h3>
<p>Returns the key as a PEM-encoded string (ASCII).</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public_x509');
</pre>
<p>With parameter 'public' uses header and footer lines:</p>

<pre>  -----BEGIN RSA PUBLIC KEY------
  -----END RSA PUBLIC KEY------
</pre>
<p>With parameter 'public_x509' uses header and footer lines:</p>

<pre>  -----BEGIN PUBLIC KEY------
  -----END PUBLIC KEY------
</pre>
<p>Support for password protected PEM keys</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private', $password);
 #or
 my $private_pem = $pk-&gt;export_key_pem('private', $password, $cipher);
 # supported ciphers: 'DES-CBC'
 #                    'DES-EDE3-CBC'
 #                    'SEED-CBC'
 #                    'CAMELLIA-128-CBC'
 #                    'CAMELLIA-192-CBC'
 #                    'CAMELLIA-256-CBC'
 #                    'AES-128-CBC'
 #                    'AES-192-CBC'
 #                    'AES-256-CBC' (DEFAULT)
</pre> <h3>export_key_jwk</h3>
<p><i>Since: CryptX-0.022</i></p>
<p>Returns a JSON string, or a hashref if the optional second argument is true.</p>
<p>Exports public/private keys as a JSON Web Key (JWK).</p>

<pre> my $private_json_text = $pk-&gt;export_key_jwk('private');
 #or
 my $public_json_text = $pk-&gt;export_key_jwk('public');
</pre>
<p>Also exports public/private keys as a Perl HASH with JWK structure.</p>

<pre> my $jwk_hash = $pk-&gt;export_key_jwk('private', 1);
 #or
 my $jwk_hash = $pk-&gt;export_key_jwk('public', 1);
</pre>
<p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> <h3>export_key_jwk_thumbprint</h3>
<p><i>Since: CryptX-0.031</i></p>
<p>Exports the key's JSON Web Key Thumbprint as a string.</p>
<p>If you don't know what this is, see RFC 7638 &lt;https://www.rfc-editor.org/rfc/rfc7638&gt;.</p>

<pre> my $thumbprint = $pk-&gt;export_key_jwk_thumbprint('SHA256');
</pre> <h3>encrypt</h3>
<p>Returns the ciphertext as a binary string.</p>

<pre> my $pk = Crypt::PK::RSA-&gt;new($pub_key_filename);
 my $ct = $pk-&gt;encrypt($message);
 #or
 my $ct = $pk-&gt;encrypt($message, $padding);
 #or
 my $ct = $pk-&gt;encrypt($message, 'oaep', $hash_name, $lparam);
 # $padding .................... [string] 'oaep' (DEFAULT), 'v1.5' or 'none' (INSECURE)
 # $hash_name (only for oaep) .. [string] 'SHA1' (DEFAULT), 'SHA256' or any other hash supported by Crypt::Digest
 # $lparam (only for oaep) ..... [binary string] DEFAULT is empty string
</pre> <h3>decrypt</h3>
<p>Returns the plaintext as a binary string.</p>

<pre> my $pk = Crypt::PK::RSA-&gt;new($priv_key_filename);
 my $pt = $pk-&gt;decrypt($ciphertext);
 #or
 my $pt = $pk-&gt;decrypt($ciphertext, $padding);
 #or
 my $pt = $pk-&gt;decrypt($ciphertext, 'oaep', $hash_name, $lparam);
 # $padding .................... [string] 'oaep' (DEFAULT), 'v1.5' or 'none' (INSECURE)
 # $hash_name (only for oaep) .. [string] 'SHA1' (DEFAULT), 'SHA256' or any other hash supported by Crypt::Digest
 # $lparam (only for oaep) ..... [binary string] DEFAULT is empty string
</pre> <h3>sign_message</h3>
<p>Returns the signature as a binary string.</p>

<pre> my $pk = Crypt::PK::RSA-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_message($message);
 #or
 my $signature = $pk-&gt;sign_message($message, $hash_name);
 #or
 my $signature = $pk-&gt;sign_message($message, $hash_name, $padding);
 #or
 my $signature = $pk-&gt;sign_message($message, $hash_name, 'pss', $saltlen);
 # $hash_name ............... [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
 # $padding ................. [string] 'pss' (DEFAULT) or 'v1.5' or 'none' (INSECURE)
 # $saltlen (only for pss) .. [integer] DEFAULT is 12
</pre>
<p><b>BEWARE:</b> The $hash_name default is 'SHA1' only for backward compatibility. SHA-1 is vulnerable to practical collision attacks and is not safe for signing messages whose content may be influenced by an attacker. Always pass an explicit hash name such as 'SHA256'. The same applies to &quot;verify_message&quot;, &quot;sign_hash&quot; and &quot;verify_hash&quot;.</p>
<p>For RSASSA-PSS with SHAKE per RFC 8702 &lt;https://www.rfc-editor.org/rfc/rfc8702&gt; use 'SHAKE128' (output 32 bytes, $saltlen = 32) or 'SHAKE256' (output 64 bytes, $saltlen = 64); both the message hash and the internal MGF use SHAKE directly as defined by RFC 8702.</p>

<pre> my $sig = $pk-&gt;sign_message($message, 'SHAKE128', 'pss', 32);  # id-RSASSA-PSS-SHAKE128
 my $sig = $pk-&gt;sign_message($message, 'SHAKE256', 'pss', 64);  # id-RSASSA-PSS-SHAKE256
</pre> <h3>verify_message</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $pk = Crypt::PK::RSA-&gt;new($pub_key_filename);
 my $valid = $pk-&gt;verify_message($signature, $message);
 #or
 my $valid = $pk-&gt;verify_message($signature, $message, $hash_name);
 #or
 my $valid = $pk-&gt;verify_message($signature, $message, $hash_name, $padding);
 #or
 my $valid = $pk-&gt;verify_message($signature, $message, $hash_name, 'pss', $saltlen);
 # $hash_name ............... [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
 # $padding ................. [string] 'pss' (DEFAULT) or 'v1.5' or 'none' (INSECURE)
 # $saltlen (only for pss) .. [integer] DEFAULT is 12
</pre> <h3>sign_hash</h3>
<p>Returns the signature as a binary string.</p>

<pre> my $pk = Crypt::PK::RSA-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_hash($message_hash);
 #or
 my $signature = $pk-&gt;sign_hash($message_hash, $hash_name);
 #or
 my $signature = $pk-&gt;sign_hash($message_hash, $hash_name, $padding);
 #or
 my $signature = $pk-&gt;sign_hash($message_hash, $hash_name, 'pss', $saltlen);
 #or
 my $signature = $pk-&gt;sign_hash($message_hash, $hash_name, 'pss', $saltlen, $mgf_hash_name);
 # $hash_name ................. [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
 # $padding ................... [string] 'pss' (DEFAULT) or 'v1.5' or 'none' (INSECURE)
 # $saltlen (pss only) ........ [integer] DEFAULT is 12
 # $mgf_hash_name (pss only) .. [string] MGF hash function name (DEFAULT: the $hash_name value)
</pre> <h3>verify_hash</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $pk = Crypt::PK::RSA-&gt;new($pub_key_filename);
 my $valid = $pk-&gt;verify_hash($signature, $message_hash);
 #or
 my $valid = $pk-&gt;verify_hash($signature, $message_hash, $hash_name);
 #or
 my $valid = $pk-&gt;verify_hash($signature, $message_hash, $hash_name, $padding);
 #or
 my $valid = $pk-&gt;verify_hash($signature, $message_hash, $hash_name, 'pss', $saltlen);
 #or
 my $valid = $pk-&gt;verify_hash($signature, $message_hash, $hash_name, 'pss', $saltlen, $mgf_hash_name);
 # $hash_name ................. [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
 # $padding ................... [string] 'pss' (DEFAULT) or 'v1.5' or 'none' (INSECURE)
 # $saltlen (pss only) ........ [integer] DEFAULT is 12
 # $mgf_hash_name (pss only) .. [string] MGF hash function name (DEFAULT: the $hash_name value)
</pre> <h3>is_private</h3>
<pre> my $rv = $pk-&gt;is_private;
 # 1 .. private key loaded
 # 0 .. public key loaded
 # undef .. no key loaded
</pre> <h3>size</h3>
<pre> my $size = $pk-&gt;size;
 # returns key size in bytes or undef if no key loaded
</pre> <h3>key2hash</h3>
<p>Returns a hashref with the key components, or &quot;undef&quot; if no key is loaded.</p>

<pre> my $hash = $pk-&gt;key2hash;
 # returns hash like this (or undef if no key loaded):
 {
   type =&gt; 1,   # integer: 1 .. private, 0 .. public
   size =&gt; 256, # integer: key size in bytes
   # all the rest are hex strings
   e  =&gt; &quot;10001&quot;, #public exponent
   d  =&gt; &quot;9ED5C3D3F866E06957CA0E9478A273C39BBDA4EEAC5B...&quot;, #private exponent
   N  =&gt; &quot;D0A5CCCAE03DF9C2F5C4C8C0CE840D62CDE279990DC6...&quot;, #modulus
   p  =&gt; &quot;D3EF0028FFAB508E2773C659E428A80FB0E9211346B4...&quot;, #p factor of N
   q  =&gt; &quot;FC07E46B163CAB6A83B8E467D169534B2077DCDEECAE...&quot;, #q factor of N
   qP =&gt; &quot;88C6D406F833DF73C8B734548E0385261AD51F4187CF...&quot;, #1/q mod p CRT param
   dP =&gt; &quot;486F142FEF0A1F53269AC43D2EE4D263E2841B60DA36...&quot;, #d mod (p - 1) CRT param
   dQ =&gt; &quot;4597284B2968B72C4212DB7E8F24360B987B80514DA9...&quot;, #d mod (q - 1) CRT param
 }
</pre> <h2>OpenSSL interoperability</h2>
<pre> ### let's have:
 # RSA private key in PEM format - rsakey.priv.pem
 # RSA public key in PEM format  - rsakey.pub.pem
 # data file to be signed or encrypted - input.data
</pre> <h3>Encrypt by OpenSSL, decrypt by Crypt::PK::RSA</h3>
<p>Create encrypted file (from commandline):</p>

<pre> openssl rsautl -encrypt -inkey rsakey.pub.pem -pubin -out input.encrypted.rsa -in input.data
</pre>
<p>Decrypt file (Perl code):</p>

<pre>  use Crypt::PK::RSA;
  use Crypt::Misc 'read_rawfile';
  my $pkrsa = Crypt::PK::RSA-&gt;new(&quot;rsakey.priv.pem&quot;);
  my $encfile = read_rawfile(&quot;input.encrypted.rsa&quot;);
  my $plaintext = $pkrsa-&gt;decrypt($encfile, 'v1.5');
  print $plaintext;
</pre> <h3>Encrypt by Crypt::PK::RSA, decrypt by OpenSSL</h3>
<p>Create encrypted file (Perl code):</p>

<pre>  use Crypt::PK::RSA;
  use Crypt::Misc 'write_rawfile';
  my $plaintext = 'secret message';
  my $pkrsa = Crypt::PK::RSA-&gt;new(&quot;rsakey.pub.pem&quot;);
  my $encrypted = $pkrsa-&gt;encrypt($plaintext, 'v1.5');
  write_rawfile(&quot;input.encrypted.rsa&quot;, $encrypted);
</pre>
<p>Decrypt file (from commandline):</p>

<pre> openssl rsautl -decrypt -inkey rsakey.priv.pem -in input.encrypted.rsa
</pre> <h3>Sign by OpenSSL, verify by Crypt::PK::RSA</h3>
<p>Create signature (from commandline):</p>

<pre> openssl dgst -sha256 -sign rsakey.priv.pem -out input.sha256-rsa.sig input.data
</pre>
<p>Verify signature (Perl code):</p>

<pre> use Crypt::PK::RSA;
 use Crypt::Digest 'digest_file';
 use Crypt::Misc 'read_rawfile';
 my $pkrsa = Crypt::PK::RSA-&gt;new(&quot;rsakey.pub.pem&quot;);
 my $signature = read_rawfile(&quot;input.sha256-rsa.sig&quot;);
 my $valid = $pkrsa-&gt;verify_hash($signature, digest_file(&quot;SHA256&quot;, &quot;input.data&quot;), &quot;SHA256&quot;, &quot;v1.5&quot;);
 print $valid ? &quot;SUCCESS&quot; : &quot;FAILURE&quot;;
</pre> <h3>Sign by Crypt::PK::RSA, verify by OpenSSL</h3>
<p>Create signature (Perl code):</p>

<pre> use Crypt::PK::RSA;
 use Crypt::Digest 'digest_file';
 use Crypt::Misc 'write_rawfile';
 my $pkrsa = Crypt::PK::RSA-&gt;new(&quot;rsakey.priv.pem&quot;);
 my $signature = $pkrsa-&gt;sign_hash(digest_file(&quot;SHA256&quot;, &quot;input.data&quot;), &quot;SHA256&quot;, &quot;v1.5&quot;);
 write_rawfile(&quot;input.sha256-rsa.sig&quot;, $signature);
</pre>
<p>Verify signature (from commandline):</p>

<pre> openssl dgst -sha256 -verify rsakey.pub.pem -signature input.sha256-rsa.sig input.data
</pre> <h3>Keys generated by Crypt::PK::RSA</h3>
<p>Generate keys (Perl code):</p>

<pre> use Crypt::PK::RSA;
 use Crypt::Misc 'write_rawfile';
 my $pkrsa = Crypt::PK::RSA-&gt;new;
 $pkrsa-&gt;generate_key(256, 65537);
 write_rawfile(&quot;rsakey.pub.der&quot;,  $pkrsa-&gt;export_key_der('public'));
 write_rawfile(&quot;rsakey.priv.der&quot;, $pkrsa-&gt;export_key_der('private'));
 write_rawfile(&quot;rsakey.pub.pem&quot;,  $pkrsa-&gt;export_key_pem('public_x509'));
 write_rawfile(&quot;rsakey.priv.pem&quot;, $pkrsa-&gt;export_key_pem('private'));
 write_rawfile(&quot;rsakey-passwd.priv.pem&quot;, $pkrsa-&gt;export_key_pem('private', 'secret'));
</pre>
<p>Use keys by OpenSSL:</p>

<pre> openssl rsa -in rsakey.priv.der -text -inform der
 openssl rsa -in rsakey.priv.pem -text
 openssl rsa -in rsakey-passwd.priv.pem -text -inform pem -passin pass:secret
 openssl rsa -in rsakey.pub.der -pubin -text -inform der
 openssl rsa -in rsakey.pub.pem -pubin -text
</pre> <h3>Keys generated by OpenSSL</h3>
<p>Generate keys:</p>

<pre> openssl genrsa -out rsakey.priv.pem 1024
 openssl rsa -in rsakey.priv.pem -out rsakey.priv.der -outform der
 openssl rsa -in rsakey.priv.pem -out rsakey.pub.pem -pubout
 openssl rsa -in rsakey.priv.pem -out rsakey.pub.der -outform der -pubout
 openssl rsa -in rsakey.priv.pem -passout pass:secret -des3 -out rsakey-passwd.priv.pem
</pre>
<p>Load keys (Perl code):</p>

<pre> use Crypt::PK::RSA;
 my $pkrsa = Crypt::PK::RSA-&gt;new;
 $pkrsa-&gt;import_key(&quot;rsakey.pub.der&quot;);
 $pkrsa-&gt;import_key(&quot;rsakey.priv.der&quot;);
 $pkrsa-&gt;import_key(&quot;rsakey.pub.pem&quot;);
 $pkrsa-&gt;import_key(&quot;rsakey.priv.pem&quot;);
 $pkrsa-&gt;import_key(&quot;rsakey-passwd.priv.pem&quot;, &quot;secret&quot;);
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&lt;https://en.wikipedia.org/wiki/RSA_%28algorithm%29&gt;</dd>
</dl>
