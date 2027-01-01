---
title: "File::LibMagic(3)"
name: "file-libmagic"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-libmagic/"
description: "File::LibMagic – Determine MIME types of data or files using libmagic"
---

<p>File::LibMagic – Determine MIME types of data or files using libmagic</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::LibMagic;
  my $magic = File::LibMagic-&gt;new;
  my $info = $magic-&gt;info_from_filename('path/to/file');
  # Prints a description like "ASCII text"
  print $info-&gt;{description};
  # Prints a MIME type like "text/plain"
  print $info-&gt;{mime_type};
  # Prints a character encoding like "us-ascii"
  print $info-&gt;{encoding};
  # Prints a MIME type with encoding like "text/plain; charset=us-ascii"
  print $info-&gt;{mime_with_encoding};
  my $file_content = read_file('path/to/file');
  $info = $magic-&gt;info_from_string($file_content);
  open my $fh, '&lt;', 'path/to/file' or die $!;
  $info = $magic-&gt;info_from_handle($fh);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;File::LibMagic&quot; module is a simple perl interface to libmagic from the file package (version 4.x or 5.x). You will need both the library (<i>libmagic.so</i>) and the header file (<i>magic.h</i>) to build this Perl module.</p> <h3>Installing libmagic</h3>
<p>On Debian/Ubuntu run:</p>

<pre>    sudo apt-get install libmagic-dev
</pre>
<p>on Red Hat run:</p>

<pre>    sudo yum install file-devel
</pre>
<p>On Mac you can use homebrew (https://brew.sh/):</p>

<pre>    brew install libmagic
</pre> <h3>Specifying lib and/or include directories</h3>
<p>On some systems, you may need to pass additional lib and include directories to the Makefile.PL. You can do this with the `--lib` and `--include` parameters:</p>

<pre>    perl Makefile.PL --lib /usr/local/lib --include /usr/local/include
</pre>
<p>You can pass these parameters multiple times to specify more than one location.</p> <h2>API</h2>
<p>This module provides an object-oriented API with the following methods:</p> <h3>File::LibMagic-&gt;new</h3>
<p>Creates a new File::LibMagic object.</p>
<p>Using the object oriented interface only opens the magic database once, which is probably most efficient for repeated uses.</p>
<p>Each &quot;File::LibMagic&quot; object loads the magic database independently of other &quot;File::LibMagic&quot; objects, so you may want to share a single object across many modules.</p>
<p>This method takes the following named parameters:</p>
<ul> <li>&quot;magic_file&quot; <p>This should be a string or an arrayref containing one or more magic files.</p> <p>If a file you provide doesn't exist the constructor will throw an exception, but only with libmagic 4.17+.</p> <p>If you don't set this parameter, the constructor will throw an exception if it can't find any magic files at all.</p> <p>Note that even if you're using a custom file, you probably <i>also</i> want to use the standard file (<i>/usr/share/misc/magic</i> on my system, yours may vary).</p> </li> <li>&quot;follow_symlinks&quot; <p>If this is true, then calls to &quot;$magic-&gt;info_from_filename&quot; will follow symlinks to the real file.</p> </li> <li>&quot;uncompress&quot; <p>If this is true, then compressed files (such as gzip files) will be uncompressed, and the various &quot;info_from_*&quot; methods will return info about the uncompressed file.</p> </li> <li>Processing limits <p>Newer versions of the libmagic library have a number of limits order to prevent malformed or malicious files from causing resource exhaustion or other errors.</p> <p>If your libmagic support it, you can set the following limits through constructor parameters. If your version does not support setting these limits, passing these options will cause the constructor to croak. In addition, the specific limits were introduced over a number of libmagic releases, and your version of libmagic may not support every parameter. Using a parameter that is not supported by your libmagic will also cause the constructor to cloak.</p> </li>
</ul> <ul> <li>&quot;max_indir&quot; <p>This limits recursion for indirection when processing entries in the magic file.</p> </li> <li>&quot;max_name&quot; <p>This limits the maximum number of levels of name/use magic that will be processed in the magic file.</p> </li> <li>&quot;max_elf_notes&quot; <p>This limits the maximum number of ELF notes that will be processed when determining a file's mime type.</p> </li> <li>&quot;max_elf_phnum&quot; <p>This limits the maximum number of ELF program sections that will be processed when determining a file's mime type.</p> </li> <li>&quot;max_elf_shnum&quot; <p>This limits the maximum number of ELF sections that will be processed when determining a file's mime type.</p> </li> <li>&quot;max_regex&quot; <p>This limits the maximum size of regexes when processing entries in the magic file.</p> </li> <li>&quot;max_bytes&quot; <p>This limits the maximum number of bytes read from a file when determining a file's mime type.</p> </li>
</ul> <p>The values of these parameters should be integer limits.</p> <dl> 
<dt>•</dt> 
<dd>&quot;max_future_compat&quot; <p>For compatibility with future additions to the libmagic processing limit parameters, you can pass a &quot;max_future_compat&quot; parameter. This is a hash reference where the keys are constant values (integers defined by libmagic, not names) and the values are the limit you want to set.</p> </dd>
</dl> <h3>$magic-&gt;info_from_filename('path/to/file')</h3>
<p>This method returns info about the given file. The return value is a hash reference with four keys:</p>
<ul> <li>&quot;description&quot; <p>A textual description of the file content like &quot;ASCII C program text&quot;.</p> </li> <li>&quot;mime_type&quot; <p>The MIME type without a character encoding, like &quot;text/x-c&quot;.</p> </li> <li>&quot;encoding&quot; <p>Just the character encoding, like &quot;us-ascii&quot;.</p> </li> <li>&quot;mime_with_encoding&quot; <p>The MIME type with a character encoding, like &quot;text/x-c; charset=us-ascii&quot;. Note that if no encoding was found, this will be the same as the &quot;mime_type&quot; key.</p> </li>
</ul> <h3>$magic-&gt;info_from_string($string)</h3>
<p>This method returns info about the contents of the given string. The string can be passed as a reference to save memory.</p>
<p>The return value is the same as that of &quot;$mime-&gt;info_from_filename&quot;.</p> <h3>$magic-&gt;info_from_handle($fh)</h3>
<p>This method returns info about the contents read from the given filehandle. It will read data starting from the handle's current position, and leave the handle at that same position after reading.</p> <h3>File::LibMagic-&gt;max_param_constant</h3>
<p>This method returns the maximum value that can be passed as a processing limit parameter to the constructor. You can use this to determine if passing a particular value in the &quot;max_future_compat&quot; constructor parameter will work.</p>
<p>This may include constant values that do not have corresponding &quot;max_X&quot; constructor keys if your version of libmagic is newer than the one used to build this distribution.</p>
<p>Conversely, if your version is older than it's possible that not all of the defined keys will be supported.</p> <h3>File::LibMagic-&gt;limit_key_is_supported($key)</h3>
<p>This method takes a processing limit key like &quot;max_indir&quot; or &quot;max_name&quot; and returns a boolean indicating whether the linked version of libmagic supports that processing limit.</p> <h2>DISCOURAGED APIS</h2>
<p>This module offers two different procedural APIs based on optional exports, the &quot;easy&quot; and &quot;complete&quot; interfaces. There is also an older OO API still available. All of these APIs are discouraged, but will not be removed in the near future, nor will using them cause any warnings.</p>
<p>I strongly recommend you use the new OO API. It's simpler than the complete interface, more efficient than the easy interface, and more featureful than the old OO API.</p> <h3>The Old OO API</h3>
<p>This API uses the same constructor as the current API.</p>
<ul> <li>$magic-&gt;checktype_contents($data) <p>Returns the MIME type of the data given as the first argument. The data can be passed as a plain scalar or as a reference to a scalar.</p> <p>This is the same value as would be returned by the &quot;file&quot; command with the &quot;-i&quot; switch.</p> </li> <li>$magic-&gt;checktype_filename($filename) <p>Returns the MIME type of the given file.</p> <p>This is the same value as would be returned by the &quot;file&quot; command with the &quot;-i&quot; switch.</p> </li> <li>$magic-&gt;describe_contents($data) <p>Returns a description (as a string) of the data given as the first argument. The data can be passed as a plain scalar or as a reference to a scalar.</p> <p>This is the same value as would be returned by the &quot;file&quot; command with no switches.</p> </li> <li>$magic-&gt;describe_filename($filename) <p>Returns a description (as a string) of the given file.</p> <p>This is the same value as would be returned by the &quot;file&quot; command with no switches.</p> </li>
</ul> <h3>The &quot;easy&quot; interface</h3>
<p>This interface is exported by:</p>

<pre>  use File::LibMagic ':easy';
</pre>
<p>This interface exports two subroutines:</p>
<ul> <li>MagicBuffer($data) <p>Returns the description of a chunk of data, just like the &quot;describe_contents&quot; method.</p> </li> <li>MagicFile($filename) <p>Returns the description of a file, just like the &quot;describe_filename&quot; method.</p> </li>
</ul> <h3>The &quot;complete&quot; interface</h3>
<p>This interface is exported by:</p>

<pre>  use File::LibMagic ':complete';
</pre>
<p>This interface exports several subroutines:</p>
<ul> <li>magic_open($flags) <p>This subroutine opens creates a magic handle. See the libmagic man page for a description of all the flags. These are exported by the &quot;:complete&quot; import.</p>  <pre>  my $handle = magic_open(MAGIC_MIME);
    </pre> </li> <li>magic_load($handle, $filename) <p>This subroutine actually loads the magic file. The $filename argument is optional. There should be a sane default compiled into your &quot;libmagic&quot; library.</p> </li> <li>magic_buffer($handle, $data) <p>This returns information about a chunk of data as a string. What it returns depends on the flags you passed to &quot;magic_open&quot;, a description, a MIME type, etc.</p> </li> <li>magic_file($handle, $filename) <p>This returns information about a file as a string. What it returns depends on the flags you passed to &quot;magic_open&quot;, a description, a MIME type, etc.</p> </li> <li>magic_close($handle) <p>Closes the magic handle.</p> </li>
</ul> <h2>EXCEPTIONS</h2>
<p>This module can throw an exception if your system runs out of memory when trying to call &quot;magic_open&quot; internally.</p> <h2>BUGS</h2>
<p>This module is totally dependent on the version of file on your system. It's possible that the tests will fail because of this. Please report these failures so I can make the tests smarter. Please make sure to report the version of file on your system as well!</p> <h2>DEPENDENCIES/PREREQUISITES</h2>
<p>This module requires file 4.x or file 5x and the associated libmagic library and headers (https://darwinsys.com/file/).</p> <h2>RELATED MODULES</h2>
<p>Andreas created File::LibMagic because he wanted to use libmagic (from file 4.x) File::MMagic only worked with file 3.x.</p>
<p>File::MimeInfo::Magic uses the magic file from freedesktop.org which is encoded in XML, and is thus not the fastest approach. See &lt;https://mail.gnome.org/archives/nautilus-list/2003-December/msg00260.html&gt; for a discussion of this issue.</p>
<p>File::Type uses a relatively small magic file, which is directly hacked into the module code. It is quite fast but the database is quite small relative to the file package.</p> <h2>SUPPORT</h2>
<p>Please submit bugs to the CPAN RT system at https://rt.cpan.org/Public/Dist/Display.html?Name=File-LibMagic or via email at bug-file-libmagic@rt.cpan.org.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/File-LibMagic/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for File-LibMagic can be found at &lt;https://github.com/houseabsolute/File-LibMagic&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://www.urth.org/fs-donation.html&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Andreas Fitzner</li> <li>Michael Hendricks &lt;michael@ndrix.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>E. Choroba &lt;choroba@matfyz.cz&gt;</li> <li>Mithun Ayachit &lt;mayachit@amfam.com&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Paul Wise &lt;pabs3@bonedaddy.net&gt;</li> <li>Tom Wyant &lt;wyant@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Andreas Fitzner, Michael Hendricks, Dave Rolsky, and Paul Wise.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
