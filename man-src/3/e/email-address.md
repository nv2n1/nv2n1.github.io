---
title: "Email::Address(3)"
name: "email-address"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-address/"
description: "Email::Address – RFC 2822 Address Parsing and Creation"
---

<p>Email::Address – RFC 2822 Address Parsing and Creation</p> <h2>VERSION</h2>
<p>version 1.913</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Address;
  my @addresses = Email::Address-&gt;parse($line);
  my $address   = Email::Address-&gt;new(Casey =&gt; 'casey@localhost');
  print $address-&gt;format;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements a regex-based RFC 2822 parser that locates email addresses in strings and returns a list of &quot;Email::Address&quot; objects found. Alternatively you may construct objects manually. The goal of this software is to be correct, and very very fast.</p>
<p>Version 1.909 and earlier of this module had vulnerabilies (CVE-2015-7686 &lt;https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-7686&gt;) and (CVE-2015-12558 &lt;https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2018-12558&gt;) which allowed specially constructed email to cause a denial of service. The reported vulnerabilities and some other pathalogical cases (meaning they really shouldn't occur in normal email) have been addressed in version 1.910 and newer. If you're running version 1.909 or older, you should update!</p>
<p>Alternatively, you could switch to <b>Email::Address::XS</b> which has a backward compatible API. <b>Why not just use that?</b></p> <h3>Package Variables</h3>
<p><b>ACHTUNG!</b> Email isn't easy (if even possible) to parse with a regex, <i>at</i> <i>least</i> if you're on a &quot;perl&quot; prior to 5.10.0. Providing regular expressions for use by other programs isn't a great idea, because it makes it hard to improve the parser without breaking the &quot;it's a regex&quot; feature. Using these regular expressions is not encouraged, and methods like &quot;Email::Address-&gt;is_addr_spec&quot; should be provided in the future.</p>
<p>Several regular expressions used in this package are useful to others. For convenience, these variables are declared as package variables that you may access from your program.</p>
<p>These regular expressions conform to the rules specified in RFC 2822.</p>
<p>You can access these variables using the full namespace. If you want short names, define them yourself.</p>

<pre>  my $addr_spec = $Email::Address::addr_spec;
</pre>
<dl> 
<dt>$Email::Address::addr_spec</dt> 
<dd>This regular expression defined what an email address is allowed to look like.</dd> 
<dt>$Email::Address::angle_addr</dt> 
<dd>This regular expression defines an $addr_spec wrapped in angle brackets.</dd> 
<dt>$Email::Address::name_addr</dt> 
<dd>This regular expression defines what an email address can look like with an optional preceding display name, also known as the &quot;phrase&quot;.</dd> 
<dt>$Email::Address::mailbox</dt> 
<dd>This is the complete regular expression defining an RFC 2822 email address with an optional preceding display name and optional following comment.</dd>
</dl> <h3>Class Methods</h3>
<dl> 
<dt>parse</dt> 
<dd> <pre>  my @addrs = Email::Address-&gt;parse(
    q[me@local, Casey &lt;me@local&gt;, &quot;Casey&quot; &lt;me@local&gt; (West)]
  );
    </pre> <p>This method returns a list of &quot;Email::Address&quot; objects it finds in the input string. <b>Please note</b> that it returns a list, and expects that it may find multiple addresses. The behavior in scalar context is undefined.</p> <p>The specification for an email address allows for infinitely nestable comments. That's nice in theory, but a little over done. By default this module allows for one (1) level of nested comments. If you think you need more, modify the $Email::Address::COMMENT_NEST_LEVEL package variable to allow more.</p>  <pre>  $Email::Address::COMMENT_NEST_LEVEL = 10; # I'm deep
    </pre> <p>The reason for this hardly-limiting limitation is simple: efficiency.</p> <p>Long strings of whitespace can be problematic for this module to parse, a bug which has not yet been adequately addressed. The default behavior is now to collapse multiple spaces into a single space, which avoids this problem. To prevent this behavior, set $Email::Address::COLLAPSE_SPACES to zero. This variable will go away when the bug is resolved properly.</p> <p>In accordance with RFC 822 and its descendants, this module demands that email addresses be ASCII only. Any non-ASCII content in the parsed addresses will cause the parser to return no results.</p> </dd> 
<dt>new</dt> 
<dd> <pre>  my $address = Email::Address-&gt;new(undef, 'casey@local');
  my $address = Email::Address-&gt;new('Casey West', 'casey@local');
  my $address = Email::Address-&gt;new(undef, 'casey@local', '(Casey)');
    </pre> <p>Constructs and returns a new &quot;Email::Address&quot; object. Takes four positional arguments: phrase, email, and comment, and original string.</p> <p>The original string should only really be set using &quot;parse&quot;.</p> </dd> 
<dt>purge_cache</dt> 
<dd> <pre>  Email::Address-&gt;purge_cache;
    </pre> <p>One way this module stays fast is with internal caches. Caches live in memory and there is the remote possibility that you will have a memory problem. On the off chance that you think you're one of those people, this class method will empty those caches.</p> <p>I've loaded over 12000 objects and not encountered a memory problem.</p> </dd> 
<dt>disable_cache</dt> 
 
<dt>enable_cache</dt> 
<dd> <pre>  Email::Address-&gt;disable_cache if memory_low();
    </pre> <p>If you'd rather not cache address parses at all, you can disable (and re-enable) the Email::Address cache with these methods. The cache is enabled by default.</p> </dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt>phrase</dt> 
<dd> <pre>  my $phrase = $address-&gt;phrase;
  $address-&gt;phrase( &quot;Me oh my&quot; );
    </pre> <p>Accessor and mutator for the phrase portion of an address.</p> </dd> 
<dt>address</dt> 
<dd> <pre>  my $addr = $address-&gt;address;
  $addr-&gt;address( &quot;me@PROTECTED.com&quot; );
    </pre> <p>Accessor and mutator for the address portion of an address.</p> </dd> 
<dt>comment</dt> 
<dd> <pre>  my $comment = $address-&gt;comment;
  $address-&gt;comment( &quot;(Work address)&quot; );
    </pre> <p>Accessor and mutator for the comment portion of an address.</p> </dd> 
<dt>original</dt> 
<dd> <pre>  my $orig = $address-&gt;original;
    </pre> <p>Accessor for the original address found when parsing, or passed to &quot;new&quot;.</p> </dd> 
<dt>host</dt> 
<dd> <pre>  my $host = $address-&gt;host;
    </pre> <p>Accessor for the host portion of an address's address.</p> </dd> 
<dt>user</dt> 
<dd> <pre>  my $user = $address-&gt;user;
    </pre> <p>Accessor for the user portion of an address's address.</p> </dd> 
<dt>format</dt> 
<dd> <pre>  my $printable = $address-&gt;format;
    </pre> <p>Returns a properly formatted RFC 2822 address representing the object.</p> </dd> 
<dt>name</dt> 
<dd> <pre>  my $name = $address-&gt;name;
    </pre> <p>This method tries very hard to determine the name belonging to the address. First the &quot;phrase&quot; is checked. If that doesn't work out the &quot;comment&quot; is looked into. If that still doesn't work out, the &quot;user&quot; portion of the &quot;address&quot; is returned.</p> <p>This method does <b>not</b> try to massage any name it identifies and instead leaves that up to someone else. Who is it to decide if someone wants their name capitalized, or if they're Irish?</p> </dd>
</dl> <h3>Overloaded Operators</h3>
<dl> 
<dt>stringify</dt> 
<dd> <pre>  print &quot;I have your email address, $address.&quot;;
    </pre> <p>Objects stringify to &quot;format&quot; by default. It's possible that you don't like that idea. Okay, then, you can change it by modifying $Email:Address::STRINGIFY. Please consider modifying this package variable using &quot;local&quot;. You might step on someone else's toes if you don't.</p>  <pre>  {
    local $Email::Address::STRINGIFY = 'host';
    print &quot;I have your address, $address.&quot;;
    #   geeknest.com
  }
  print &quot;I have your address, $address.&quot;;
  #   &quot;Casey West&quot; &lt;casey@geeknest.com&gt;
    </pre> <p>Modifying this package variable is now deprecated. Subclassing is now the recommended approach.</p> </dd>
</dl> <h3>Did I Mention Fast?</h3>
<p>On his 1.8GHz Apple MacBook, rjbs gets these results:</p>

<pre>  $ perl -Ilib bench/ea-vs-ma.pl bench/corpus.txt 5
                   Rate  Mail::Address Email::Address
  Mail::Address  2.59/s             --           -44%
  Email::Address 4.59/s            77%             --
  $ perl -Ilib bench/ea-vs-ma.pl bench/corpus.txt 25
                   Rate  Mail::Address Email::Address
  Mail::Address  2.58/s             --           -67%
  Email::Address 7.84/s           204%             --
  $ perl -Ilib bench/ea-vs-ma.pl bench/corpus.txt 50
                   Rate  Mail::Address Email::Address
  Mail::Address  2.57/s             --           -70%
  Email::Address 8.53/s           232%             --
</pre>
<p>...unfortunately, a known bug causes a loss of speed the string to parse has certain known characteristics, and disabling cache will also degrade performance.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Kevin Riggle and Tatsuhiko Miyagawa for tests for annoying phrase-quoting bugs!</p> <h2>AUTHORS</h2>
<ul> <li>Casey West</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex Vandiver &lt;alex@chmrr.net&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Glenn Fowler &lt;cebjyre@cpan.org&gt;</li> <li>Jim Brandt &lt;jbrandt@bestpractical.com&gt;</li> <li>Kevin Falcone &lt;kevin@jibsheet.com&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ruslan Zakirov &lt;ruz@bestpractical.com&gt;</li> <li>sunnavy &lt;sunnavy@bestpractical.com&gt;</li> <li>William Yardley &lt;pep@veggiechinese.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
