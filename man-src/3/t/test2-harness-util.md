---
title: "Test2::Harness::Util(3)"
name: "test2-harness-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util/"
description: "Test2::Harness::Util – General utiliy functions."
---

<p>Test2::Harness::Util – General utiliy functions.</p>  <h2>METHODS</h2> <h3>MISC</h3>
<dl> 
<dt>apply_encoding($fh, $enc)</dt> 
<dd>Apply the specified encoding to the filehandle. <p><b>Justification</b>: PERLBUG 31923 &lt;https://rt.perl.org/Public/Bug/Display.html?id=31923&gt; If utf8 is requested we use ':utf8' instead of ':encoding(utf8)' in order to avoid the thread segfault.</p> <p>This is a reusable implementation of this:</p>  <pre>    sub apply_encoding {
        my ($fh, $enc) = @_;
        return unless $enc;
        return binmode($fh, &quot;:utf8&quot;) if $enc =~ m/^utf-?8$/i;
        binmode($fh, &quot;:encoding($enc)&quot;);
    }
    </pre> </dd> 
<dt>$clean = clean_path($path)</dt> 
<dd>Take a file path and clean it up to a minimal absolute path if possible. Always returns a path, but if it cannot be cleaned up it is unchanged.</dd> 
<dt>$hashref = find_libraries($search)</dt> 
 
<dt>$hashref = find_libraries($search, @paths)</dt> 
<dd>@INC is used if no @paths are provided. <p>$search should be a module name with &quot;*&quot; wildcards replacing sections.</p>  <pre>    find_libraries('Foo::*::Baz')
    find_libraries('*::Bar::Baz')
    find_libraries('Foo::Bar::*')
    </pre> <p>These all look for modules matching the search, this is a good way to find plugins, or similar patterns.</p> <p>The result is a hashref of &quot;{ $module =&gt; $path }&quot;. If a module exists in more than 1 search path the first is used.</p> </dd> 
<dt>$mod = fqmod($prefix, $mod)</dt> 
<dd>This will automatically add $prefix to $mod with '::' to join them. If $mod starts with the '+' character the character will be removed and the result returned without prepending $prefix.</dd> 
<dt>hub_truth</dt> 
<dd>This is an internal implementation detail, do not use it.</dd> 
<dt>$hashref = parse_exit($?)</dt> 
<dd>This parses the exit value as typically stored in $?. <p>Resulting hash:</p>  <pre>    {
        sig =&gt; ($? &amp; 127), # Signal value if the exit was caused by a signal
        err =&gt; ($? &gt;&gt; 8),  # Actual exit code, if any.
        dmp =&gt; ($? &amp; 128), # Was there a core dump?
        all =&gt; $?,         # Original exit value, unchanged
    }
    </pre> </dd> 
<dt>@list = process_includes(%PARAMS)</dt> 
<dd>This method will build up a list of include dirs fit for @INC. The returned list should contain only unique values, in proper order. <p>Params:</p> </dd>
</dl> <dl> 
<dt>list =&gt; \@START</dt> 
<dd>Paths to start the new list. <p>Optional.</p> </dd> 
<dt>ch_dir =&gt; $path</dt> 
<dd>Prefix to prepend to all paths in the &quot;list&quot; param. No effect without an initial list.</dd> 
<dt>include_current =&gt; $bool</dt> 
<dd>This will add all paths from @INC to the output, after the initial list. Note that '.', if in @INC will be moved to the end of the final output.</dd> 
<dt>clean =&gt; $bool</dt> 
<dd>If included all paths except '.' will be cleaned using clean_path().</dd> 
<dt>include_dot =&gt; $bool</dt> 
<dd>If true '.' will be appended to the end of the output. <p><b>Note</b> even if this is set to false '.' may still be included if it was in the initial list, or if it was in @INC and @INC was included using the &quot;include_current&quot; parameter.</p> </dd>
</dl>  <h3>FOR DEALING WITH MODULE &lt;-&gt; FILE CONVERSION</h3>
<p>These convert between module names like &quot;Foo::Bar&quot; and filenames like &quot;Foo/Bar.pm&quot;.</p>
<dl> 
<dt>$file = mod2file($mod)</dt> 
 
<dt>$mod = file2mod($file)</dt> 

</dl> <h3>FOR READING/WRITING FILES</h3>
<dl> 
<dt>$fh = open_file($path, $mode)</dt> 
 
<dt>$fh = open_file($path)</dt> 
<dd>If no mode is provided '&lt;' is assumed. <p>This will open the file at $path and return a filehandle.</p> <p>An exception will be thrown if the file cannot be opened.</p> <p><b>NOTE:</b> This will automatically use IO::Uncompress::Bunzip2 or IO::Uncompress::Gunzip to uncompress the file if it has a .bz2 or .gz extension.</p> </dd> 
<dt>$text = read_file($file)</dt> 
<dd>This will open the file at $path and return all its contents. <p>An exception will be thrown if the file cannot be opened.</p> <p><b>NOTE:</b> This will automatically use IO::Uncompress::Bunzip2 or IO::Uncompress::Gunzip to uncompress the file if it has a .bz2 or .gz extension.</p> </dd> 
<dt>$fh = maybe_open_file($path)</dt> 
 
<dt>$fh = maybe_open_file($path, $mode)</dt> 
<dd>If no mode is provided '&lt;' is assumed. <p>This will open the file at $path and return a filehandle.</p> <p>&quot;undef&quot; is returned if the file cannot be opened.</p> <p><b>NOTE:</b> This will automatically use IO::Uncompress::Bunzip2 or IO::Uncompress::Gunzip to uncompress the file if it has a .bz2 or .gz extension.</p> </dd> 
<dt>$text = maybe_read_file($path)</dt> 
<dd>This will open the file at $path and return all its contents. <p>This will return &quot;undef&quot; if the file cannot be opened.</p> <p><b>NOTE:</b> This will automatically use IO::Uncompress::Bunzip2 or IO::Uncompress::Gunzip to uncompress the file if it has a .bz2 or .gz extension.</p> </dd> 
<dt>@content = write_file($path, @content)</dt> 
<dd>Write content to the specified file. This will open the file with mode '&gt;', write the content, then close the file. <p>An exception will be thrown if any part fails.</p> </dd> 
<dt>@content = write_file_atomic($path, @content)</dt> 
<dd>This will open a temporary file, write the content, close the file, then rename the file to the desired $path. This is essentially an atomic write in that $file will not exist until all content is written, preventing other processes from doing a partial read while @content is being written.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
