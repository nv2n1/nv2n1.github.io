---

title: "enc2xs(1)"
name: "enc2xs"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enc2xs/"
description: "enc2xs – - Perl Encode Module Generator"
---

<p>enc2xs -- Perl Encode Module Generator</p> <h2>SYNOPSIS</h2>
<pre><code>  enc2xs -[options]
  enc2xs -M ModName mapfiles...
  enc2xs -C</code></pre><h2>DESCRIPTION</h2>
<p><i>enc2xs</i> builds a Perl extension for use by Encode from either Unicode Character Mapping files (.ucm) or Tcl Encoding Files (.enc). Besides being used internally during the build process of the Encode module, you can use <i>enc2xs</i> to add your own encoding to perl. No knowledge of XS is necessary.</p> <h2>Quick Guide</h2>
<p>If you want to know as little about Perl as possible but need to add a new encoding, just read this chapter and forget the rest.</p>
<dl> 
<dt>0.</dt> 
<dd>Have a .ucm file ready. You can get it from somewhere or you can write your own from scratch or you can grab one from the Encode distribution and customize it. For the UCM format, see the next Chapter. In the example below, I'll call my theoretical encoding myascii, defined in <i>my.ucm</i>. &quot;$&quot; is a shell prompt.  <pre>  $ ls -F
  my.ucm
    </pre> </dd> 
<dt>1.</dt> 
<dd>Issue a command as follows;  <pre>  $ enc2xs -M My my.ucm
  generating Makefile.PL
  generating My.pm
  generating README
  generating Changes
    </pre> <p>Now take a look at your current directory. It should look like this.</p>  <pre>  $ ls -F
  Makefile.PL   My.pm         my.ucm        t/
    </pre> <p>The following files were created.</p>  <pre>  Makefile.PL - MakeMaker script
  My.pm       - Encode submodule
  t/My.t      - test file
    </pre> </dd>
</dl> <dl> 
<dt>1.1.</dt> 
<dd>If you want *.ucm installed together with the modules, do as follows;  <pre>  $ mkdir Encode
  $ mv *.ucm Encode
  $ enc2xs -M My Encode/*ucm
    </pre> </dd>
</dl> 
<dl> 
<dt>2.</dt> 
<dd>Edit the files generated. You don't have to if you have no time AND no intention to give it to someone else. But it is a good idea to edit the pod and to add more tests.</dd> 
<dt>3.</dt> 
<dd>Now issue a command all Perl Mongers love:  <pre>  $ perl Makefile.PL
  Writing Makefile for Encode::My
    </pre> </dd> 
<dt>4.</dt> 
<dd>Now all you have to do is make.  <pre>  $ make
  cp My.pm blib/lib/Encode/My.pm
  /usr/local/bin/perl /usr/local/bin/enc2xs -Q -O \
    -o encode_t.c -f encode_t.fnm
  Reading myascii (myascii)
  Writing compiled form
  128 bytes in string tables
  384 bytes (75%) saved spotting duplicates
  1 bytes (0.775%) saved using substrings
  ....
  chmod 644 blib/arch/auto/Encode/My/My.bs
  $
    </pre> <p>The time it takes varies depending on how fast your machine is and how large your encoding is. Unless you are working on something big like euc-tw, it won't take too long.</p> </dd> 
<dt>5.</dt> 
<dd>You can &quot;make install&quot; already but you should test first.  <pre>  $ make test
  PERL_DL_NONLAZY=1 /usr/local/bin/perl -Iblib/arch -Iblib/lib \
    -e 'use Test::Harness  qw(&amp;runtests $verbose); \
    $verbose=0; runtests @ARGV;' t/*.t
  t/My....ok
  All tests successful.
  Files=1, Tests=2,  0 wallclock secs
   ( 0.09 cusr + 0.01 csys = 0.09 CPU)
    </pre> </dd> 
<dt>6.</dt> 
<dd>If you are content with the test result, just &quot;make install&quot;</dd> 
<dt>7.</dt> 
<dd>If you want to add your encoding to Encode's demand-loading list (so you don't have to &quot;use Encode::YourEncoding&quot;), run  <pre>  enc2xs -C
    </pre> <p>to update Encode::ConfigLocal, a module that controls local settings. After that, &quot;use Encode;&quot; is enough to load your encodings on demand.</p> </dd>
</dl> <h2>The Unicode Character Map</h2>
<p>Encode uses the Unicode Character Map (UCM) format for source character mappings. This format is used by IBM's ICU package and was adopted by Nick Ing-Simmons for use with the Encode module. Since UCM is more flexible than Tcl's Encoding Map and far more user-friendly, this is the recommended format for Encode now.</p>
<p>A UCM file looks like this.</p>

<pre>  #
  # Comments
  #
  &lt;code_set_name&gt; &quot;US-ascii&quot; # Required
  &lt;code_set_alias&gt; &quot;ascii&quot;   # Optional
  &lt;mb_cur_min&gt; 1             # Required; usually 1
  &lt;mb_cur_max&gt; 1             # Max. # of bytes/char
  &lt;subchar&gt; \x3F             # Substitution char
  #
  CHARMAP
  &lt;U0000&gt; \x00 |0 # &lt;control&gt;
  &lt;U0001&gt; \x01 |0 # &lt;control&gt;
  &lt;U0002&gt; \x02 |0 # &lt;control&gt;
  ....
  &lt;U007C&gt; \x7C |0 # VERTICAL LINE
  &lt;U007D&gt; \x7D |0 # RIGHT CURLY BRACKET
  &lt;U007E&gt; \x7E |0 # TILDE
  &lt;U007F&gt; \x7F |0 # &lt;control&gt;
  END CHARMAP
</pre>
<ul> <li>Anything that follows &quot;#&quot; is treated as a comment.</li> <li>The header section continues until a line containing the word CHARMAP. This section has a form of <i>&lt;keyword&gt; value</i>, one pair per line. Strings used as values must be quoted. Barewords are treated as numbers. <i>\xXX</i> represents a byte. <p>Most of the keywords are self-explanatory. <i>subchar</i> means substitution character, not subcharacter. When you decode a Unicode sequence to this encoding but no matching character is found, the byte sequence defined here will be used. For most cases, the value here is \x3F; in ASCII, this is a question mark.</p> </li> <li>CHARMAP starts the character map section. Each line has a form as follows:  <pre>  &lt;UXXXX&gt; \xXX.. |0 # comment
    ^     ^      ^
    |     |      +- Fallback flag
    |     +-------- Encoded byte sequence
    +-------------- Unicode Character ID in hex
    </pre> <p>The format is roughly the same as a header section except for the fallback flag: | followed by 0..3. The meaning of the possible values is as follows:</p> </li>
</ul> <dl> 
<dt>|0</dt> 
<dd>Round trip safe. A character decoded to Unicode encodes back to the same byte sequence. Most characters have this flag.</dd> 
<dt>|1</dt> 
<dd>Fallback for unicode -&gt; encoding. When seen, enc2xs adds this character for the encode map only.</dd> 
<dt>|2</dt> 
<dd>Skip sub-char mapping should there be no code point.</dd> 
<dt>|3</dt> 
<dd>Fallback for encoding -&gt; unicode. When seen, enc2xs adds this character for the decode map only.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>And finally, END OF CHARMAP ends the section.</dd>
</dl>
<p>When you are manually creating a UCM file, you should copy ascii.ucm or an existing encoding which is close to yours, rather than write your own from scratch.</p>
<p>When you do so, make sure you leave at least <b>U0000</b> to <b>U0020</b> as is, unless your environment is EBCDIC.</p>
<p><b>CAVEAT</b>: not all features in UCM are implemented. For example, icu:state is not used. Because of that, you need to write a perl module if you want to support algorithmical encodings, notably the ISO-2022 series. Such modules include Encode::JP::2022_JP, Encode::KR::2022_KR, and Encode::TW::HZ.</p> <h3>Coping with duplicate mappings</h3>
<p>When you create a map, you SHOULD make your mappings round-trip safe. That is, encode('your-encoding', decode('your-encoding', $data)) eq $data stands for all characters that are marked as &quot;|0&quot;. Here is how to make sure:</p>
<ul> <li>Sort your map in Unicode order.</li> <li>When you have a duplicate entry, mark either one with '|1' or '|3'.</li> <li>And make sure the '|1' or '|3' entry FOLLOWS the '|0' entry.</li>
</ul>
<p>Here is an example from big5-eten.</p>

<pre>  &lt;U2550&gt; \xF9\xF9 |0
  &lt;U2550&gt; \xA2\xA4 |3
</pre>
<p>Internally Encoding -&gt; Unicode and Unicode -&gt; Encoding Map looks like this;</p>

<pre>  E to U               U to E
  --------------------------------------
  \xF9\xF9 =&gt; U2550    U2550 =&gt; \xF9\xF9
  \xA2\xA4 =&gt; U2550
</pre>
<p>So it is round-trip safe for \xF9\xF9. But if the line above is upside down, here is what happens.</p>

<pre>  E to U               U to E
  --------------------------------------
  \xA2\xA4 =&gt; U2550    U2550 =&gt; \xF9\xF9
  (\xF9\xF9 =&gt; U2550 is now overwritten!)
</pre>
<p>The Encode package comes with <i>ucmlint</i>, a crude but sufficient utility to check the integrity of a UCM file. Check under the Encode/bin directory for this.</p>
<p>When in doubt, you can use <i>ucmsort</i>, yet another utility under Encode/bin directory.</p> <h2>Bookmarks</h2>
<ul> <li>ICU Home Page &lt;http://www.icu-project.org/&gt;</li> <li>ICU Character Mapping Tables &lt;http://site.icu-project.org/charts/charset&gt;</li> <li>ICU:Conversion Data &lt;http://www.icu-project.org/userguide/conversion-data.html&gt;</li>
</ul> <h2>SEE ALSO</h2>
<p>Encode, perlmod, perlpod</p>
