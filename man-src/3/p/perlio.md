---
title: "PerlIO(3)"
name: "perlio"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio/"
description: "PerlIO – On demand loader for PerlIO layers and root of PerlIO::* name space"
---

<p>PerlIO – On demand loader for PerlIO layers and root of PerlIO::* name space</p> <h2>SYNOPSIS</h2>
<pre><code>  # support platform-native and CRLF text files
  open(my $fh, "&lt;:crlf", "my.txt") or die "open failed: $!";
  # append UTF-8 encoded text
  open(my $fh, "&gt;&gt;:encoding(UTF-8)", "some.log")
    or die "open failed: $!";
  # portably open a binary file for reading
  open(my $fh, "&lt;", "his.jpg") or die "open failed: $!";
  binmode($fh) or die "binmode failed: $!";
  Shell:
    PERLIO=:perlio perl ....</code></pre><h2>DESCRIPTION</h2>
<p>When an undefined layer 'foo' is encountered in an &quot;open&quot; or &quot;binmode&quot; layer specification then C code performs the equivalent of:</p>

<pre>  use PerlIO 'foo';
</pre>
<p>The Perl code in PerlIO.pm then attempts to locate a layer by doing</p>

<pre>  require PerlIO::foo;
</pre>
<p>Otherwise the &quot;PerlIO&quot; package is a place holder for additional PerlIO related functions.</p> <h3>Layers</h3>
<p>Generally speaking, PerlIO layers (previously sometimes referred to as &quot;disciplines&quot;) are an ordered stack applied to a filehandle (specified as a space- or colon-separated list, conventionally written with a leading colon). Each layer performs some operation on any input or output, except when bypassed such as with &quot;sysread&quot; or &quot;syswrite&quot;. Read operations go through the stack in the order they are set (left to right), and write operations in the reverse order.</p>
<p>There are also layers which actually just set flags on lower layers, or layers that modify the current stack but don't persist on the stack themselves; these are referred to as pseudo-layers.</p>
<p>When opening a handle, it will be opened with any layers specified explicitly in the <b>open()</b> call (or the platform defaults, if specified as a colon with no following layers).</p>
<p>If layers are not explicitly specified, the handle will be opened with the layers specified by the ${^OPEN} variable (usually set by using the open pragma for a lexical scope, or the &quot;-C&quot; command-line switch or &quot;PERL_UNICODE&quot; environment variable for the main program scope).</p>
<p>If layers are not specified in the <b>open()</b> call or &quot;${^OPEN}&quot; variable, the handle will be opened with the default layer stack configured for that architecture; see &quot;Defaults and how to override them&quot;.</p>
<p>Some layers will automatically insert required lower level layers if not present; for example &quot;:perlio&quot; will insert &quot;:unix&quot; below itself for low level IO, and &quot;:encoding&quot; will insert the platform defaults for buffered IO.</p>
<p>The &quot;binmode&quot; function can be called on an opened handle to push additional layers onto the stack, which may also modify the existing layers. &quot;binmode&quot; called with no layers will remove or unset any existing layers which transform the byte stream, making the handle suitable for binary data.</p>
<p>The following layers are currently defined:</p>
<dl> 
<dt>:unix</dt> 
<dd>Lowest level layer which provides basic PerlIO operations in terms of UNIX/POSIX numeric file descriptor calls (<b>open()</b>, <b>read()</b>, <b>write()</b>, <b>lseek()</b>, <b>close()</b>). It is used even on non-Unix architectures, and most other layers operate on top of it.</dd> 
<dt>:stdio</dt> 
<dd>Layer which calls &quot;fread&quot;, &quot;fwrite&quot; and &quot;fseek&quot;/&quot;ftell&quot; etc. Note that as this is &quot;real&quot; stdio it will ignore any layers beneath it and go straight to the operating system via the C library as usual. This layer implements both low level IO and buffering, but is rarely used on modern architectures.</dd> 
<dt>:perlio</dt> 
<dd>A from scratch implementation of buffering for PerlIO. Provides fast access to the buffer for &quot;sv_gets&quot; which implements Perl's readline/&lt;&gt; and in general attempts to minimize data copying. <p>&quot;:perlio&quot; will insert a &quot;:unix&quot; layer below itself to do low level IO.</p> </dd> 
<dt>:crlf</dt> 
<dd>A layer that implements DOS/Windows like CRLF line endings. On read converts pairs of CR,LF to a single &quot;\n&quot; newline character. On write converts each &quot;\n&quot; to a CR,LF pair. Note that this layer will silently refuse to be pushed on top of itself. <p>It currently does <i>not</i> mimic MS-DOS as far as treating of Control-Z as being an end-of-file marker.</p> <p>On DOS/Windows like architectures where this layer is part of the defaults, it also acts like the &quot;:perlio&quot; layer, and removing the CRLF translation (such as with &quot;:raw&quot;) will only unset the CRLF translation flag. Since Perl 5.14, you can also apply another &quot;:crlf&quot; layer later, such as when the CRLF translation must occur after an encoding layer. On other architectures, it is a mundane CRLF translation layer and can be added and removed normally.</p>  <pre>    # translate CRLF after encoding on Perl 5.14 or newer
    binmode $fh, &quot;:raw:encoding(UTF-16LE):crlf&quot;
      or die &quot;binmode failed: $!&quot;;
    </pre> </dd> 
<dt>:utf8</dt> 
<dd>Pseudo-layer that declares that the stream accepts Perl's <i>internal</i> upgraded encoding of characters, which is approximately UTF-8 on ASCII machines, but UTF-EBCDIC on EBCDIC machines. This allows any character Perl can represent to be read from or written to the stream. <p>This layer (which actually sets a flag on the preceding layer, and is implicitly set by any &quot;:encoding&quot; layer) does not translate or validate byte sequences. It instead indicates that the byte stream will have been arranged by other layers to be provided in Perl's internal upgraded encoding, which Perl code (and correctly written XS code) will interpret as decoded Unicode characters.</p> <p><b>CAUTION</b>: Do not use this layer to translate from UTF-8 bytes, as invalid UTF-8 or binary data will result in malformed Perl strings. It is unlikely to produce invalid UTF-8 when used for output, though it will instead produce UTF-EBCDIC on EBCDIC systems. The :encoding(UTF-8) layer (hyphen is significant) is preferred as it will ensure translation between valid UTF-8 bytes and valid Unicode characters.</p> </dd> 
<dt>:bytes</dt> 
<dd>This is the inverse of the &quot;:utf8&quot; pseudo-layer. It turns off the flag on the layer below so that data read from it is considered to be Perl's internal downgraded encoding, thus interpreted as the native single-byte encoding of Latin-1 or EBCDIC. Likewise on output Perl will warn if a &quot;wide&quot; character (a codepoint not in the range 0..255) is written to a such a stream. <p>This is very dangerous to push on a handle using an &quot;:encoding&quot; layer, as such a layer assumes to be working with Perl's internal upgraded encoding, so you will likely get a mangled result. Instead use &quot;:raw&quot; or &quot;:pop&quot; to remove encoding layers.</p> </dd> 
<dt>:raw</dt> 
<dd>The &quot;:raw&quot; pseudo-layer is <i>defined</i> as being identical to calling binmode($fh) - the stream is made suitable for passing binary data, i.e. each byte is passed as-is. The stream will still be buffered (but this was not always true before Perl 5.14). <p>In Perl 5.6 and some books the &quot;:raw&quot; layer is documented as the inverse of the &quot;:crlf&quot; layer. That is no longer the case - other layers which would alter the binary nature of the stream are also disabled. If you want UNIX line endings on a platform that normally does CRLF translation, but still want UTF-8 or encoding defaults, the appropriate thing to do is to add &quot;:perlio&quot; to the PERLIO environment variable, or open the handle explicitly with that layer, to replace the platform default of &quot;:crlf&quot;.</p> <p>The implementation of &quot;:raw&quot; is as a pseudo-layer which when &quot;pushed&quot; pops itself and then any layers which would modify the binary data stream. (Undoing &quot;:utf8&quot; and &quot;:crlf&quot; may be implemented by clearing flags rather than popping layers but that is an implementation detail.)</p> <p>As a consequence of the fact that &quot;:raw&quot; normally pops layers, it usually only makes sense to have it as the only or first element in a layer specification. When used as the first element it provides a known base on which to build e.g.</p>  <pre>    open(my $fh,&quot;&gt;:raw:encoding(UTF-8)&quot;,...)
      or die &quot;open failed: $!&quot;;
    </pre> <p>will construct a &quot;binary&quot; stream regardless of the platform defaults, but then enable UTF-8 translation.</p> </dd> 
<dt>:pop</dt> 
<dd>A pseudo-layer that removes the top-most layer. Gives Perl code a way to manipulate the layer stack. Note that &quot;:pop&quot; only works on real layers and will not undo the effects of pseudo-layers or flags like &quot;:utf8&quot;. An example of a possible use might be:  <pre>    open(my $fh,...) or die &quot;open failed: $!&quot;;
    ...
    binmode($fh,&quot;:encoding(...)&quot;) or die &quot;binmode failed: $!&quot;;
    # next chunk is encoded
    ...
    binmode($fh,&quot;:pop&quot;) or die &quot;binmode failed: $!&quot;;
    # back to un-encoded
    </pre> <p>A more elegant (and safer) interface is needed.</p> </dd>
</dl> <h3>Custom Layers</h3>
<p>It is possible to write custom layers in addition to the above builtin ones, both in C/XS and Perl, as a module named &quot;PerlIO::&lt;layer name&gt;&quot;. Some custom layers come with the Perl distribution.</p>
<dl> 
<dt>:encoding</dt> 
<dd>Use :encoding(ENCODING) to transparently do character set and encoding transformations, for example from Shift-JIS to Unicode. Note that an &quot;:encoding&quot; also enables &quot;:utf8&quot;. See PerlIO::encoding for more information.</dd> 
<dt>:mmap</dt> 
<dd>A layer which implements &quot;reading&quot; of files by using mmap() to make a (whole) file appear in the process's address space, and then using that as PerlIO's &quot;buffer&quot;. This <i>may</i> be faster in certain circumstances for large files, and may result in less physical memory use when multiple processes are reading the same file. <p>Files which are not mmap()-able revert to behaving like the &quot;:perlio&quot; layer. Writes also behave like the &quot;:perlio&quot; layer, as mmap() for write needs extra house-keeping (to extend the file) which negates any advantage.</p> <p>The &quot;:mmap&quot; layer will not exist if the platform does not support mmap(). See PerlIO::mmap for more information.</p> </dd> 
<dt>:via</dt> 
<dd>:via(MODULE) allows a transformation to be applied by an arbitrary Perl module, for example compression / decompression, encryption / decryption. See PerlIO::via for more information.</dd> 
<dt>:scalar</dt> 
<dd>A layer implementing &quot;in memory&quot; files using scalar variables, automatically used in place of the platform defaults for IO when opening such a handle. As such, the scalar is expected to act like a file, only containing or storing bytes. See PerlIO::scalar for more information.</dd>
</dl> <h3>Alternatives to raw</h3>
<p>To get a binary stream an alternate method is to use:</p>

<pre>    open(my $fh,&quot;&lt;&quot;,&quot;whatever&quot;) or die &quot;open failed: $!&quot;;
    binmode($fh) or die &quot;binmode failed: $!&quot;;
</pre>
<p>This has the advantage of being backward compatible with older versions of Perl that did not use PerlIO or where &quot;:raw&quot; was buggy (as it was before Perl 5.14).</p>
<p>To get an unbuffered stream specify an unbuffered layer (e.g. &quot;:unix&quot;) in the open call:</p>

<pre>    open(my $fh,&quot;&lt;:unix&quot;,$path) or die &quot;open failed: $!&quot;;
</pre> <h3>Defaults and how to override them</h3>
<p>If the platform is MS-DOS like and normally does CRLF to &quot;\n&quot; translation for text files then the default layers are:</p>

<pre>  :unix:crlf
</pre>
<p>Otherwise if &quot;Configure&quot; found out how to do &quot;fast&quot; IO using the system's stdio (not common on modern architectures), then the default layers are:</p>

<pre>  :stdio
</pre>
<p>Otherwise the default layers are</p>

<pre>  :unix:perlio
</pre>
<p>Note that the &quot;default stack&quot; depends on the operating system and on the Perl version, and both the compile-time and runtime configurations of Perl. The default can be overridden by setting the environment variable PERLIO to a space or colon separated list of layers, however this cannot be used to set layers that require loading modules like &quot;:encoding&quot;.</p>
<p>This can be used to see the effect of/bugs in the various layers e.g.</p>

<pre>  cd .../perl/t
  PERLIO=:stdio  ./perl harness
  PERLIO=:perlio ./perl harness
</pre>
<p>For the various values of PERLIO see &quot;PERLIO&quot; in perlrun.</p>
<p>The following table summarizes the default layers on UNIX-like and DOS-like platforms and depending on the setting of $ENV{PERLIO}:</p>

<pre> PERLIO     UNIX-like                   DOS-like
 ------     ---------                   --------
 unset / &quot;&quot; :unix:perlio / :stdio [1]   :unix:crlf
 :stdio     :stdio                      :stdio
 :perlio    :unix:perlio                :unix:perlio
 # [1] &quot;:stdio&quot; if Configure found out how to do &quot;fast stdio&quot; (depends
 # on the stdio implementation) and in Perl 5.8, else &quot;:unix:perlio&quot;
</pre> <h3>Querying the layers of filehandles</h3>
<p>The following returns the <b>names</b> of the PerlIO layers on a filehandle.</p>

<pre>   my @layers = PerlIO::get_layers($fh); # Or FH, *FH, &quot;FH&quot;.
</pre>
<p>The layers are returned in the order an <b>open()</b> or <b>binmode()</b> call would use them, and without colons.</p>
<p>By default the layers from the input side of the filehandle are returned; to get the output side, use the optional &quot;output&quot; argument:</p>

<pre>   my @layers = PerlIO::get_layers($fh, output =&gt; 1);
</pre>
<p>(Usually the layers are identical on either side of a filehandle but for example with sockets there may be differences.)</p>
<p>There is no <b>set_layers()</b>, nor does <b>get_layers()</b> return a tied array mirroring the stack, or anything fancy like that. This is not accidental or unintentional. The PerlIO layer stack is a bit more complicated than just a stack (see for example the behaviour of &quot;:raw&quot;). You are supposed to use <b>open()</b> and <b>binmode()</b> to manipulate the stack.</p>
<p><b>Implementation details follow, please close your eyes.</b></p>
<p>The arguments to layers are by default returned in parentheses after the name of the layer, and certain layers (like &quot;:utf8&quot;) are not real layers but instead flags on real layers; to get all of these returned separately, use the optional &quot;details&quot; argument:</p>

<pre>   my @layer_and_args_and_flags = PerlIO::get_layers($fh, details =&gt; 1);
</pre>
<p>The result will be up to be three times the number of layers: the first element will be a name, the second element the arguments (unspecified arguments will be &quot;undef&quot;), the third element the flags, the fourth element a name again, and so forth.</p>
<p><b>You may open your eyes now.</b></p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &lt;nick@ing-simmons.net&gt;</p> <h2>SEE ALSO</h2>
<p>&quot;binmode&quot; in perlfunc, &quot;open&quot; in perlfunc, perlunicode, perliol, Encode</p>
