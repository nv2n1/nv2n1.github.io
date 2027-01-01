---
title: "Config::Tiny(3)"
name: "config-tiny"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-tiny/"
description: "Config::Tiny – Read/Write .ini style files with as little code as possible"
---

<p>Config::Tiny – Read/Write .ini style files with as little code as possible</p> <h2>SYNOPSIS</h2>
<pre><code>        # In your configuration file
        rootproperty=blah
        [section]
        one=twp
        greetings[]=Hello
        three= four
        Foo =Bar
        greetings[]=World!
        empty=
        # In your program
        use Config::Tiny;
        # Create an empty config
        my $Config = Config::Tiny-&gt;new;
        # Create a config with data
        my $config = Config::Tiny-&gt;new({
                _ =&gt; { rootproperty =&gt; "Bar" },
                section =&gt; { one =&gt; "value", Foo =&gt; 42 } });
        # Open the config
        $Config = Config::Tiny-&gt;read( 'file.conf' );
        $Config = Config::Tiny-&gt;read( 'file.conf', 'utf8' ); # Neither ':' nor '&lt;:' prefix!
        $Config = Config::Tiny-&gt;read( 'file.conf', 'encoding(iso-8859-1)');
        # Reading properties
        my $rootproperty = $Config-&gt;{_}-&gt;{rootproperty};
        my $one = $Config-&gt;{section}-&gt;{one};
        my $Foo = $Config-&gt;{section}-&gt;{Foo};
        # Changing data
        $Config-&gt;{newsection} = { this =&gt; 'that' }; # Add a section
        $Config-&gt;{section}-&gt;{Foo} = 'Not Bar!';     # Change a value
        delete $Config-&gt;{_};                        # Delete a value or section
        # Save a config
        $Config-&gt;write( 'file.conf' );
        $Config-&gt;write( 'file.conf', 'utf8' ); # Neither ':' nor '&gt;:' prefix!
        # Shortcuts
        my($rootproperty) = $$Config{_}{rootproperty};
        my($config) = Config::Tiny -&gt; read_string('alpha=bet');
        my($value)  = $$config{_}{alpha}; # $value is 'bet'.
        my($config) = Config::Tiny -&gt; read_string("[init]\nalpha=bet");
        my($value)  = $$config{init}{alpha}; # $value is 'bet'.</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Config::Tiny&quot; is a Perl class to read and write .ini style configuration files with as little code as possible, reducing load time and memory overhead.</p>
<p>Most of the time it is accepted that Perl applications use a lot of memory and modules.</p>
<p>The *::Tiny family of modules is specifically intended to provide an ultralight alternative to the standard modules.</p>
<p>This module is primarily for reading human written files, and anything we write shouldn't need to have documentation/comments. If you need something with more power move up to Config::Simple, Config::General or one of the many other &quot;Config::*&quot; modules.</p>
<p>Lastly, Config::Tiny does <b>not</b> preserve your comments, whitespace, or the order of your config file.</p>
<p>See Config::Tiny::Ordered (and possibly others) for the preservation of the order of the entries in the file.</p> <h2>CONFIGURATION FILE SYNTAX</h2>
<p>Files are the same format as for MS Windows &quot;*.ini&quot; files. For example:</p>

<pre>        [section]
        var1=value1
        var2=value2
</pre>
<p>But see also ARRAY SYNTAX just below.</p>
<p>If a property is outside of a section at the beginning of a file, it will be assigned to the &quot;root section&quot;, available at &quot;$Config-&gt;{_}&quot;.</p>
<p>Lines starting with '#' or ';' are considered comments and ignored, as are blank lines.</p>
<p>When writing back to the config file, all comments, custom whitespace, and the ordering of your config file elements are discarded. If you need to keep the human elements of a config when writing back, upgrade to something better, this module is not for you.</p> <h2>ARRAY SYNTAX</h2> <h3>Basic Syntax</h3>
<p>As of V 2.30, this module supports the case of a key having an array of values.</p>
<p>Sample data (copied from t/test.conf):</p>

<pre>        root=something
        [section]
        greetings[]=Hello
        one=two
        Foo=Bar
        greetings[]=World!
        this=Your Mother!
        blank=
        [Section Two]
        something else=blah
         remove = whitespace
</pre>
<p>Note specifically that the key name greetings has the empty bracket pair [] as a suffix. This tells the code that it is not to overwrite the 1st value with the 2nd value, but rather to push these values onto a stack called 'greetings'.</p>
<p>Note also that you could have used:</p>

<pre>        [section]
        greetings[]=Hello
        greetings[]=World!
        one=two
        Foo=Bar
        this=Your Mother!
        blank=
</pre>
<p>Clearly, the 2 lines using greetings[] do not have to be side-by-side.</p>
<p>If you use e.g. Data::Dumper::Concise to give you a <b>Dumper()</b> function (not method), then 'say Dumper($Config)' the output will look like:</p>

<pre>        bless( {
          &quot;Section Two&quot; =&gt; {
             remove =&gt; &quot;whitespace&quot;,
             &quot;something else&quot; =&gt; &quot;blah&quot;,
           },
           _ =&gt; {
             root =&gt; &quot;something&quot;,
           },
           section =&gt; {
             Foo =&gt; &quot;Bar&quot;,
             blank =&gt; &quot;&quot;,
             greetings =&gt; [
               &quot;Hello&quot;,
               &quot;World!&quot;,
             ],
             one =&gt; &quot;two&quot;,
             this =&gt; &quot;Your Mother!&quot;,
           },
         }, 'Config::Tiny' )
</pre>
<p>You can see this structure in t/02.main.t starting at line 45. Observe too that the key names are reported in alphabetical order (by the module Data::Dumper::Concise) despite the differing order in the setting of these keys, and that the array syntax result is that greetings has an array for a value.</p>
<p>To access these values, use code like this:</p>

<pre>        Dumper($Config);
        Dumper($Config-&gt;{section});
        Dumper($Config-&gt;{section}-&gt;{greetings});
        Dumper($Config-&gt;{section}-&gt;{greetings}-&gt;[0]);
        Dumper($Config-&gt;{section}-&gt;{greetings}-&gt;[1]);
        Dumper(ref $Config);
</pre> <h3>Warning</h3>
<p>$Config is a blessed value, which means it is accessed differently than if it was a hash ref. The latter could be accessed as:</p>

<pre>        Dumper($$Config{section}{greetings}); # Don't do this for blessed values!
</pre>
<p>Finally, if a hash ref rather than a blessed value, you could also use, as above:</p>

<pre>        Dumper($Config-&gt;{section}-&gt;{greetings}); # Don't do this for blessed values!
</pre>
<p>My (Ron Savage) personal preference for hashrefs is the one without the gross '-&gt;' chars, but that requires you to double up the initial $ character (which I hope you noticed!).</p> <h2>METHODS</h2> <h3><b>errstr()</b></h3>
<p>Returns a string representing the most recent error, or the empty string.</p>
<p>You can also retrieve the error message from the $Config::Tiny::errstr variable.</p> <h3>new([$config])</h3>
<p>Here, the [] indicate an optional parameter.</p>
<p>The constructor &quot;new&quot; creates and returns a &quot;Config::Tiny&quot; object.</p>
<p>This will normally be a new, empty configuration, but you may also pass a hashref here which will be turned into an object of this class. This hashref should have a structure suitable for a configuration file, that is, a hash of hashes where the key &quot;_&quot; is treated specially as the root section.</p> <h3>read($filename, [$encoding])</h3>
<p>Here, the [] indicate an optional parameter.</p>
<p>The &quot;read&quot; constructor reads a config file, $filename, and returns a new &quot;Config::Tiny&quot; object containing the properties in the file.</p>
<p>$encoding may be used to indicate the encoding of the file, e.g. 'utf8' or 'encoding(iso-8859-1)'.</p>
<p>Do not add a prefix to $encoding, such as '&lt;' or '&lt;:'.</p>
<p>Returns the object on success, or &quot;undef&quot; on error.</p>
<p>When &quot;read&quot; fails, &quot;Config::Tiny&quot; sets an error message internally you can recover via &quot;Config::Tiny-&gt;errstr&quot;. Although in <b>some</b> cases a failed &quot;read&quot; will also set the operating system error variable $!, not all errors do and you should not rely on using the $! variable.</p>
<p>See t/04.utf8.t and t/04.utf8.txt.</p> <h3>read_string($string)</h3>
<p>The &quot;read_string&quot; method takes as argument the contents of a config file as a string and returns the &quot;Config::Tiny&quot; object for it.</p> <h3>write($filename, [$encoding])</h3>
<p>Here, the [] indicate an optional parameter.</p>
<p>The &quot;write&quot; method generates the file content for the properties, and writes it to disk to the filename specified.</p>
<p>$encoding may be used to indicate the encoding of the file, e.g. 'utf8' or 'encoding(iso-8859-1)'.</p>
<p>Do not add a prefix to $encoding, such as '&gt;' or '&gt;:'.</p>
<p>Returns true on success or &quot;undef&quot; on error.</p>
<p>See t/04.utf8.t and t/04.utf8.txt.</p> <h3><b>write_string()</b></h3>
<p>Generates the file content for the object and returns it as a string.</p> <h2>FAQ</h2> <h3>What happens if a key is repeated?</h3>
<p>Case 1: The last value is retained, overwriting any previous values.</p>
<p>See t/06.repeat.key.t for sample code.</p>
<p>Case 2: However, by using the new array syntax, as of V 2.30, you can assign a set of values to a key.</p>
<p>For details, see the &quot;ARRAY SYNTAX&quot; section above for sample code.</p>
<p>See t/test.conf for sample data.</p> <h3>Why can't I put comments at the ends of lines?</h3>
<dl> 
<dt>o The # char is only introduces a comment when it's at the start of a line.</dt> 
<dd>So a line like:  <pre>        key=value # A comment
    </pre> <p>Sets key to 'value # A comment', which, presumably, you did not intend.</p> <p>This conforms to the syntax discussed in &quot;CONFIGURATION FILE SYNTAX&quot;.</p> </dd> 
<dt>o Comments matching /\s\;\s.+$//g; are ignored.</dt> 
<dd>This means you can't preserve the suffix using:  <pre>        key = Prefix ; Suffix
    </pre> <p>Result: key is now 'Prefix'.</p> <p>But you can do this:</p>  <pre>        key = Prefix;Suffix
    </pre> <p>Result: key is now 'Prefix;Suffix'.</p> <p>Or this:</p>  <pre>        key = Prefix; Suffix
    </pre> <p>Result: key is now 'Prefix; Suffix'.</p> </dd>
</dl>
<p>See t/07.trailing.comment.t.</p> <h3>Why can't I omit the '=' signs?</h3>
<p>E.g.:</p>

<pre>        [Things]
        my =
        list =
        of =
        things =
</pre>
<p>Instead of:</p>

<pre>        [Things]
        my
        list
        of
        things
</pre>
<p>Because the use of '=' signs is a type of mandatory documentation. It indicates that that section contains 4 items, and not 1 odd item split over 4 lines.</p> <h3>Why do I have to assign the result of a method call to a variable?</h3>
<p>This question comes from RT#85386.</p>
<p>Yes, the syntax may seem odd, but you don't have to call both <b>new()</b> and <b>read_string()</b>.</p>
<p>Try:</p>

<pre>        perl -MData::Dumper -MConfig::Tiny -E 'my $c=Config::Tiny-&gt;read_string(&quot;one=s&quot;); say Dumper $c'
</pre>
<p>Or:</p>

<pre>        my($config) = Config::Tiny -&gt; read_string('alpha=bet');
        my($value)  = $$config{_}{alpha}; # $value is 'bet'.
</pre>
<p>Or even, a bit ridiculously:</p>

<pre>        my($value) = ${Config::Tiny -&gt; read_string('alpha=bet')}{_}{alpha}; # $value is 'bet'.
</pre> <h3>Can I use a file called '0' (zero)?</h3>
<p>Yes. See t/05.zero.t (test code) and t/0 (test data).</p> <h2>CAVEATS</h2>
<p>Some edge cases in section headers are not supported, and additionally may not be detected when writing the config file.</p>
<p>Specifically, section headers with leading whitespace, trailing whitespace, or newlines anywhere in the section header, will not be written correctly to the file and may cause file corruption.</p> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Config-Tiny.git&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Config-Tiny/issues&gt;</p>
<p>For other issues, or commercial enhancement or support, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Maintanence from V 2.15: Ron Savage &lt;http://savage.net.au/&gt;.</p> <h2>ACKNOWLEGEMENTS</h2>
<p>Thanks to Sherzod Ruzmetov &lt;sherzodr@cpan.org&gt; for Config::Simple, which inspired this module by being not quite &quot;simple&quot; enough for me :).</p> <h2>SEE ALSO</h2>
<p>See, amongst many: Config::Simple and Config::General.</p>
<p>See Config::Tiny::Ordered (and possibly others) for the preservation of the order of the entries in the file.</p>
<p>IOD. Ini On Drugs.</p>
<p>IOD::Examples</p>
<p>App::IODUtils</p>
<p>Config::IOD::Reader</p>
<p>Config::Perl::V. Config data from Perl itself.</p>
<p>Config::Onion</p>
<p>Config::IniFiles</p>
<p>Config::INIPlus</p>
<p>Config::Hash. Allows nested data.</p>
<p>Config::MVP. Author: RJBS. Uses Moose. Extremely complex.</p>
<p>Config::TOML. See next few lines:</p>
<p>&lt;https://github.com/dlc/toml&gt;</p>
<p>&lt;https://github.com/alexkalderimis/config-toml.pl&gt;. 1 Star rating.</p>
<p>&lt;https://github.com/toml-lang/toml&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
