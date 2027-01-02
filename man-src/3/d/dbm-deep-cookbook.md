---
title: "DBM::Deep::Cookbook(3)"
name: "dbm-deep-cookbook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-cookbook/"
description: "DBM::Deep::Cookbook – Cookbook for DBM::Deep"
---

<p>DBM::Deep::Cookbook – Cookbook for DBM::Deep</p> <h2>DESCRIPTION</h2>
<p>This is the Cookbook for DBM::Deep. It contains useful tips and tricks, plus some examples of how to do common tasks.</p> <h2>RECIPES</h2> <h3>Unicode data</h3>
<p>If possible, it is highly recommended that you upgrade your database to version 2 (using the <i>utils/upgrade_db.pl</i> script in the CPAN distribution), in order to use Unicode.</p>
<p>If your databases are still shared by perl installations with older DBM::Deep versions, you can use filters to encode strings on the fly:</p>

<pre>  my $db = DBM::Deep-&gt;new( ... );
  my $encode_sub = sub { my $s = shift; utf8::encode($s); $s };
  my $decode_sub = sub { my $s = shift; utf8::decode($s); $s };
  $db-&gt;set_filter( 'store_value' =&gt; $encode_sub );
  $db-&gt;set_filter( 'fetch_value' =&gt; $decode_sub );
  $db-&gt;set_filter( 'store_key' =&gt; $encode_sub );
  $db-&gt;set_filter( 'fetch_key' =&gt; $decode_sub );
</pre>
<p>A previous version of this cookbook recommended using &quot;binmode $db-&gt;_fh, &quot;:utf8&quot;&quot;, but that is <i>not</i> a good idea, as it could easily corrupt the database.</p> <h3>Real-time Encryption Example</h3>
<p><b>NOTE</b>: This is just an example of how to write a filter. This most definitely should <b>NOT</b> be taken as a proper way to write a filter that does encryption. (Furthermore, it fails to take Unicode into account.)</p>
<p>Here is a working example that uses the <i>Crypt::Blowfish</i> module to do real-time encryption / decryption of keys &amp; values with DBM::Deep Filters. Please visit &lt;http://search.cpan.org/search?module=Crypt::Blowfish&gt; for more on <i>Crypt::Blowfish</i>. You'll also need the <i>Crypt::CBC</i> module.</p>

<pre>  use DBM::Deep;
  use Crypt::Blowfish;
  use Crypt::CBC;
  my $cipher = Crypt::CBC-&gt;new({
      'key'             =&gt; 'my secret key',
      'cipher'          =&gt; 'Blowfish',
      'iv'              =&gt; '$KJh#(}q',
      'regenerate_key'  =&gt; 0,
      'padding'         =&gt; 'space',
      'prepend_iv'      =&gt; 0
  });
  my $db = DBM::Deep-&gt;new(
      file =&gt; &quot;foo-encrypt.db&quot;,
      filter_store_key =&gt; \&amp;my_encrypt,
      filter_store_value =&gt; \&amp;my_encrypt,
      filter_fetch_key =&gt; \&amp;my_decrypt,
      filter_fetch_value =&gt; \&amp;my_decrypt,
  );
  $db-&gt;{key1} = &quot;value1&quot;;
  $db-&gt;{key2} = &quot;value2&quot;;
  print &quot;key1: &quot; . $db-&gt;{key1} . &quot;\n&quot;;
  print &quot;key2: &quot; . $db-&gt;{key2} . &quot;\n&quot;;
  undef $db;
  exit;
  sub my_encrypt {
      return $cipher-&gt;encrypt( $_[0] );
  }
  sub my_decrypt {
      return $cipher-&gt;decrypt( $_[0] );
  }
</pre> <h3>Real-time Compression Example</h3>
<p>Here is a working example that uses the <i>Compress::Zlib</i> module to do real-time compression / decompression of keys &amp; values with DBM::Deep Filters. Please visit &lt;http://search.cpan.org/search?module=Compress::Zlib&gt; for more on <i>Compress::Zlib</i>.</p>

<pre>  use DBM::Deep;
  use Compress::Zlib;
  my $db = DBM::Deep-&gt;new(
      file =&gt; &quot;foo-compress.db&quot;,
      filter_store_key =&gt; \&amp;my_compress,
      filter_store_value =&gt; \&amp;my_compress,
      filter_fetch_key =&gt; \&amp;my_decompress,
      filter_fetch_value =&gt; \&amp;my_decompress,
  );
  $db-&gt;{key1} = &quot;value1&quot;;
  $db-&gt;{key2} = &quot;value2&quot;;
  print &quot;key1: &quot; . $db-&gt;{key1} . &quot;\n&quot;;
  print &quot;key2: &quot; . $db-&gt;{key2} . &quot;\n&quot;;
  undef $db;
  exit;
  sub my_compress {
      my $s = shift;
      utf8::encode($s);
      return Compress::Zlib::memGzip( $s ) ;
  }
  sub my_decompress {
      my $s = Compress::Zlib::memGunzip( shift ) ;
      utf8::decode($s);
      return $s;
  }
</pre>
<p><b>Note:</b> Filtering of keys only applies to hashes. Array &quot;keys&quot; are actually numerical index numbers, and are not filtered.</p> <h2>Custom Digest Algorithm</h2>
<p>DBM::Deep by default uses the <i>Message Digest 5</i> (MD5) algorithm for hashing keys. However you can override this, and use another algorithm (such as SHA-256) or even write your own. But please note that DBM::Deep currently expects zero collisions, so your algorithm has to be <i>perfect</i>, so to speak. Collision detection may be introduced in a later version.</p>
<p>You can specify a custom digest algorithm by passing it into the parameter list for <b>new()</b>, passing a reference to a subroutine as the 'digest' parameter, and the length of the algorithm's hashes (in bytes) as the 'hash_size' parameter. Here is a working example that uses a 256-bit hash from the <i>Digest::SHA256</i> module. Please see &lt;http://search.cpan.org/search?module=Digest::SHA256&gt; for more information.</p>
<p>The value passed to your digest function will be encoded as UTF-8 if the database is in version 2 format or higher.</p>

<pre>  use DBM::Deep;
  use Digest::SHA256;
  my $context = Digest::SHA256::new(256);
  my $db = DBM::Deep-&gt;new(
      filename =&gt; &quot;foo-sha.db&quot;,
      digest =&gt; \&amp;my_digest,
      hash_size =&gt; 32,
  );
  $db-&gt;{key1} = &quot;value1&quot;;
  $db-&gt;{key2} = &quot;value2&quot;;
  print &quot;key1: &quot; . $db-&gt;{key1} . &quot;\n&quot;;
  print &quot;key2: &quot; . $db-&gt;{key2} . &quot;\n&quot;;
  undef $db;
  exit;
  sub my_digest {
      return substr( $context-&gt;hash($_[0]), 0, 32 );
  }
</pre>
<p><b>Note:</b> Your returned digest strings must be <b>EXACTLY</b> the number of bytes you specify in the hash_size parameter (in this case 32). Undefined behavior will occur otherwise.</p>
<p><b>Note:</b> If you do choose to use a custom digest algorithm, you must set it every time you access this file. Otherwise, the default (MD5) will be used.</p> <h2>PERFORMANCE</h2>
<p>Because DBM::Deep is a conncurrent datastore, every change is flushed to disk immediately and every read goes to disk. This means that DBM::Deep functions at the speed of disk (generally 10-20ms) vs. the speed of RAM (generally 50-70ns), or at least 150-200x slower than the comparable in-memory datastructure in Perl.</p>
<p>There are several techniques you can use to speed up how DBM::Deep functions.</p>
<ul> <li>Put it on a ramdisk <p>The easiest and quickest mechanism to making DBM::Deep run faster is to create a ramdisk and locate the DBM::Deep file there. Doing this as an option may become a feature of DBM::Deep, assuming there is a good ramdisk wrapper on CPAN.</p> </li> <li>Work at the tightest level possible <p>It is much faster to assign the level of your db that you are working with to an intermediate variable than to re-look it up every time. Thus</p>  <pre>  # BAD
  while ( my ($k, $v) = each %{$db-&gt;{foo}{bar}{baz}} ) {
    ...
  }
  # GOOD
  my $x = $db-&gt;{foo}{bar}{baz};
  while ( my ($k, $v) = each %$x ) {
    ...
  }
    </pre> </li> <li>Make your file as tight as possible <p>If you know that you are not going to use more than 65KB in your database, consider using the &quot;pack_size =&gt; 'small'&quot; option. This will instruct DBM::Deep to use 16bit addresses, meaning that the seek times will be less.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p><b>DBM::Deep</b>(3), <b>Digest::MD5</b>(3), <b>Digest::SHA256</b>(3), <b>Crypt::Blowfish</b>(3), <b>Compress::Zlib</b>(3)</p>
