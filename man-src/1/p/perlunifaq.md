---

title: "perlunifaq(1)"
name: "perlunifaq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlunifaq/"
description: "perlunifaq – Perl Unicode FAQ"
---

<p>perlunifaq – Perl Unicode FAQ</p> <h2>Q and A</h2>
<p>This is a list of questions and answers about Unicode in Perl, intended to be read after perlunitut.</p> <h3>perlunitut isn't really a Unicode tutorial, is it?</h3>
<p>No, and this isn't really a Unicode FAQ.</p>
<p>Perl has an abstracted interface for all supported character encodings, so this is actually a generic &quot;Encode&quot; tutorial and &quot;Encode&quot; FAQ. But many people think that Unicode is special and magical, and I didn't want to disappoint them, so I decided to call the document a Unicode tutorial.</p> <h3>What character encodings does Perl support?</h3>
<p>To find out which character encodings your Perl supports, run:</p>

<pre>    perl -MEncode -le &quot;print for Encode-&gt;encodings(':all')&quot;
</pre> <h3>Which version of perl should I use?</h3>
<p>Well, if you can, upgrade to the most recent, but certainly 5.8.1 or newer. The tutorial and FAQ assume the latest release.</p>
<p>You should also check your modules, and upgrade them if necessary. For example, HTML::Entities requires version &gt;= 1.32 to function correctly, even though the changelog is silent about this.</p> <h3>What about binary data, like images?</h3>
<p>Well, apart from a bare &quot;binmode $fh&quot;, you shouldn't treat them specially. (The binmode is needed because otherwise Perl may convert line endings on Win32 systems.)</p>
<p>Be careful, though, to never combine text strings with binary strings. If you need text in a binary stream, encode your text strings first using the appropriate encoding, then join them with binary strings. See also: &quot;What if I don't encode?&quot;.</p> <h3>When should I decode or encode?</h3>
<p>Whenever you're communicating text with anything that is external to your perl process, like a database, a text file, a socket, or another program. Even if the thing you're communicating with is also written in Perl.</p> <h3>What if I don't decode?</h3>
<p>Whenever your encoded, binary string is used together with a text string, Perl will assume that your binary string was encoded with ISO-8859-1, also known as latin-1. If it wasn't latin-1, then your data is unpleasantly converted. For example, if it was UTF-8, the individual bytes of multibyte characters are seen as separate characters, and then again converted to UTF-8. Such double encoding can be compared to double HTML encoding (&quot;&amp;amp;gt;&quot;), or double URI encoding (%253E).</p>
<p>This silent implicit decoding is known as &quot;upgrading&quot;. That may sound positive, but it's best to avoid it.</p> <h3>What if I don't encode?</h3>
<p>It depends on what you output and how you output it.</p>
<p><i>Output via a filehandle</i></p>
<ul> <li>If the string's characters are all code point 255 or lower, Perl outputs bytes that match those code points. This is what happens with encoded strings. It can also, though, happen with unencoded strings that happen to be all code point 255 or lower.</li> <li>Otherwise, Perl outputs the string encoded as UTF-8. This only happens with strings you neglected to encode. Since that should not happen, Perl also throws a &quot;wide character&quot; warning in this case.</li>
</ul>
<p><i>Other output mechanisms (e.g., </i><i>&quot;exec&quot;</i><i>, </i><i>&quot;chdir&quot;</i><i>, ..)</i></p>
<p>Your text string will be sent using the bytes in Perl's internal format.</p>
<p>Because the internal format is often UTF-8, these bugs are hard to spot, because UTF-8 is usually the encoding you wanted! But don't be lazy, and don't use the fact that Perl's internal format is UTF-8 to your advantage. Encode explicitly to avoid weird bugs, and to show to maintenance programmers that you thought this through.</p> <h3>Is there a way to automatically decode or encode?</h3>
<p>If all data that comes from a certain handle is encoded in exactly the same way, you can tell the PerlIO system to automatically decode everything, with the &quot;encoding&quot; layer. If you do this, you can't accidentally forget to decode or encode anymore, on things that use the layered handle.</p>
<p>You can provide this layer when &quot;open&quot;ing the file:</p>

<pre>  open my $fh, '&gt;:encoding(UTF-8)', $filename;  # auto encoding on write
  open my $fh, '&lt;:encoding(UTF-8)', $filename;  # auto decoding on read
</pre>
<p>Or if you already have an open filehandle:</p>

<pre>  binmode $fh, ':encoding(UTF-8)';
</pre>
<p>Some database drivers for DBI can also automatically encode and decode, but that is sometimes limited to the UTF-8 encoding.</p> <h3>What if I don't know which encoding was used?</h3>
<p>Do whatever you can to find out, and if you have to: guess. (Don't forget to document your guess with a comment.)</p>
<p>You could open the document in a web browser, and change the character set or character encoding until you can visually confirm that all characters look the way they should.</p>
<p>There is no way to reliably detect the encoding automatically, so if people keep sending you data without charset indication, you may have to educate them.</p> <h3>Can I use Unicode in my Perl sources?</h3>
<p>Yes, you can! If your sources are UTF-8 encoded, you can indicate that with the &quot;use utf8&quot; pragma.</p>

<pre>    use utf8;
</pre>
<p>This doesn't do anything to your input, or to your output. It only influences the way your sources are read. You can use Unicode in string literals, in identifiers (but they still have to be &quot;word characters&quot; according to &quot;\w&quot;), and even in custom delimiters.</p> <h3>Data::Dumper doesn't restore the UTF8 flag; is it broken?</h3>
<p>No, Data::Dumper's Unicode abilities are as they should be. There have been some complaints that it should restore the UTF8 flag when the data is read again with &quot;eval&quot;. However, you should really not look at the flag, and nothing indicates that Data::Dumper should break this rule.</p>
<p>Here's what happens: when Perl reads in a string literal, it sticks to 8 bit encoding as long as it can. (But perhaps originally it was internally encoded as UTF-8, when you dumped it.) When it has to give that up because other characters are added to the text string, it silently upgrades the string to UTF-8.</p>
<p>If you properly encode your strings for output, none of this is of your concern, and you can just &quot;eval&quot; dumped data as always.</p> <h3>Why do regex character classes sometimes match only in the ASCII range?</h3>
<p>Starting in Perl 5.14 (and partially in Perl 5.12), just put a &quot;use feature 'unicode_strings'&quot; near the beginning of your program. Within its lexical scope you shouldn't have this problem. It also is automatically enabled under &quot;use feature ':5.12'&quot; or &quot;use v5.12&quot; or using &quot;-E&quot; on the command line for Perl 5.12 or higher.</p>
<p>The rationale for requiring this is to not break older programs that rely on the way things worked before Unicode came along. Those older programs knew only about the ASCII character set, and so may not work properly for additional characters. When a string is encoded in UTF-8, Perl assumes that the program is prepared to deal with Unicode, but when the string isn't, Perl assumes that only ASCII is wanted, and so those characters that are not ASCII characters aren't recognized as to what they would be in Unicode. &quot;use feature 'unicode_strings'&quot; tells Perl to treat all characters as Unicode, whether the string is encoded in UTF-8 or not, thus avoiding the problem.</p>
<p>However, on earlier Perls, or if you pass strings to subroutines outside the feature's scope, you can force Unicode rules by changing the encoding to UTF-8 by doing utf8::upgrade($string). This can be used safely on any string, as it checks and does not change strings that have already been upgraded.</p>
<p>For a more detailed discussion, see Unicode::Semantics on CPAN.</p> <h3>Why do some characters not uppercase or lowercase correctly?</h3>
<p>See the answer to the previous question.</p> <h3>How can I determine if a string is a text string or a binary string?</h3>
<p>You can't. Some use the UTF8 flag for this, but that's misuse, and makes well behaved modules like Data::Dumper look bad. The flag is useless for this purpose, because it's off when an 8 bit encoding (by default ISO-8859-1) is used to store the string.</p>
<p>This is something you, the programmer, has to keep track of; sorry. You could consider adopting a kind of &quot;Hungarian notation&quot; to help with this.</p> <h3>How do I convert from encoding FOO to encoding BAR?</h3>
<p>By first converting the FOO-encoded byte string to a text string, and then the text string to a BAR-encoded byte string:</p>

<pre>    my $text_string = decode('FOO', $foo_string);
    my $bar_string  = encode('BAR', $text_string);
</pre>
<p>or by skipping the text string part, and going directly from one binary encoding to the other:</p>

<pre>    use Encode qw(from_to);
    from_to($string, 'FOO', 'BAR');  # changes contents of $string
</pre>
<p>or by letting automatic decoding and encoding do all the work:</p>

<pre>    open my $foofh, '&lt;:encoding(FOO)', 'example.foo.txt';
    open my $barfh, '&gt;:encoding(BAR)', 'example.bar.txt';
    print { $barfh } $_ while &lt;$foofh&gt;;
</pre> <h3>What are &quot;decode_utf8&quot; and &quot;encode_utf8&quot;?</h3>
<p>These are alternate syntaxes for &quot;decode('utf8', ...)&quot; and &quot;encode('utf8', ...)&quot;. Do not use these functions for data exchange. Instead use &quot;decode('UTF-8', ...)&quot; and &quot;encode('UTF-8', ...)&quot;; see &quot;What's the difference between UTF-8 and utf8?&quot; below.</p> <h3>What is a &quot;wide character&quot;?</h3>
<p>This is a term used for characters occupying more than one byte.</p>
<p>The Perl warning &quot;Wide character in ...&quot; is caused by such a character. With no specified encoding layer, Perl tries to fit things into a single byte. When it can't, it emits this warning (if warnings are enabled), and uses UTF-8 encoded data instead.</p>
<p>To avoid this warning and to avoid having different output encodings in a single stream, always specify an encoding explicitly, for example with a PerlIO layer:</p>

<pre>    binmode STDOUT, &quot;:encoding(UTF-8)&quot;;
</pre> <h2>INTERNALS</h2> <h3>What is &quot;the UTF8 flag&quot;?</h3>
<p>Please, unless you're hacking the internals, or debugging weirdness, don't think about the UTF8 flag at all. That means that you very probably shouldn't use &quot;is_utf8&quot;, &quot;_utf8_on&quot; or &quot;_utf8_off&quot; at all.</p>
<p>The UTF8 flag, also called SvUTF8, is an internal flag that indicates that the current internal representation is UTF-8. Without the flag, it is assumed to be ISO-8859-1. Perl converts between these automatically. (Actually Perl usually assumes the representation is ASCII; see &quot;Why do regex character classes sometimes match only in the ASCII range?&quot; above.)</p>
<p>One of Perl's internal formats happens to be UTF-8. Unfortunately, Perl can't keep a secret, so everyone knows about this. That is the source of much confusion. It's better to pretend that the internal format is some unknown encoding, and that you always have to encode and decode explicitly.</p> <h3>What about the &quot;use bytes&quot; pragma?</h3>
<p>Don't use it. It makes no sense to deal with bytes in a text string, and it makes no sense to deal with characters in a byte string. Do the proper conversions (by decoding/encoding), and things will work out well: you get character counts for decoded data, and byte counts for encoded data.</p>
<p>&quot;use bytes&quot; is usually a failed attempt to do something useful. Just forget about it.</p> <h3>What about the &quot;use encoding&quot; pragma?</h3>
<p>Don't use it. Unfortunately, it assumes that the programmer's environment and that of the user will use the same encoding. It will use the same encoding for the source code and for STDIN and STDOUT. When a program is copied to another machine, the source code does not change, but the STDIO environment might.</p>
<p>If you need non-ASCII characters in your source code, make it a UTF-8 encoded file and &quot;use utf8&quot;.</p>
<p>If you need to set the encoding for STDIN, STDOUT, and STDERR, for example based on the user's locale, &quot;use open&quot;.</p> <h3>What is the difference between &quot;:encoding&quot; and &quot;:utf8&quot;?</h3>
<p>Because UTF-8 is one of Perl's internal formats, you can often just skip the encoding or decoding step, and manipulate the UTF8 flag directly.</p>
<p>Instead of :encoding(UTF-8), you can simply use &quot;:utf8&quot;, which skips the encoding step if the data was already represented as UTF8 internally. This is widely accepted as good behavior when you're writing, but it can be dangerous when reading, because it causes internal inconsistency when you have invalid byte sequences. Using &quot;:utf8&quot; for input can sometimes result in security breaches, so please use :encoding(UTF-8) instead.</p>
<p>Instead of &quot;decode&quot; and &quot;encode&quot;, you could use &quot;_utf8_on&quot; and &quot;_utf8_off&quot;, but this is considered bad style. Especially &quot;_utf8_on&quot; can be dangerous, for the same reason that &quot;:utf8&quot; can.</p>
<p>There are some shortcuts for oneliners; see -C in perlrun.</p> <h3>What's the difference between &quot;UTF-8&quot; and &quot;utf8&quot;?</h3>
<p>&quot;UTF-8&quot; is the official standard. &quot;utf8&quot; is Perl's way of being liberal in what it accepts. If you have to communicate with things that aren't so liberal, you may want to consider using &quot;UTF-8&quot;. If you have to communicate with things that are too liberal, you may have to use &quot;utf8&quot;. The full explanation is in &quot;UTF-8 vs. utf8 vs. UTF8&quot; in Encode.</p>
<p>&quot;UTF-8&quot; is internally known as &quot;utf-8-strict&quot;. The tutorial uses UTF-8 consistently, even where utf8 is actually used internally, because the distinction can be hard to make, and is mostly irrelevant.</p>
<p>For example, utf8 can be used for code points that don't exist in Unicode, like 9999999, but if you encode that to UTF-8, you get a substitution character (by default; see &quot;Handling Malformed Data&quot; in Encode for more ways of dealing with this.)</p>
<p>Okay, if you insist: the &quot;internal format&quot; is utf8, not UTF-8. (When it's not some other encoding.)</p> <h3>I lost track; what encoding is the internal format really?</h3>
<p>It's good that you lost track, because you shouldn't depend on the internal format being any specific encoding. But since you asked: by default, the internal format is either ISO-8859-1 (latin-1), or utf8, depending on the history of the string. On EBCDIC platforms, this may be different even.</p>
<p>Perl knows how it stored the string internally, and will use that knowledge when you &quot;encode&quot;. In other words: don't try to find out what the internal encoding for a certain string is, but instead just encode it into the encoding that you want.</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;#####@juerd.nl&gt;</p> <h2>SEE ALSO</h2>
<p>perlunicode, perluniintro, Encode</p>
