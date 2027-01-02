---
title: "Test::File::Contents(3)"
name: "test-file-contents"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file-contents/"
description: "Test::File::Contents – Test routines for examining the contents of files"
---

<p>Test::File::Contents – Test routines for examining the contents of files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::File::Contents;
  file_contents_eq         $file,  $string,  $description;
  file_contents_eq_or_diff $file,  $string,  $description;
  file_contents_like       $file,  qr/foo/,  $description;
  file_md5sum_is           $file,  $md5sum,  $description;
  files_eq                 $file1, $file2,   $description;
  files_eq_or_diff         $file1, $file2,   $description;</code></pre><h2>DESCRIPTION</h2>
<p>Got an app that generates files? Then you need to test those files to make sure that their contents are correct. This module makes that easy. Use its test functions to make sure that the contents of files are exactly what you expect them to be.</p> <h2>INTERFACE</h2> <h3>Options</h3>
<p>These test functions take an optional hash reference of options which may include one or more of these options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 
<dd>The encoding in which the file is encoded. This will be used in an I/O layer to read in the file, so that it can be properly decoded to Perl's internal representation. Examples include &quot;UTF-8&quot;, &quot;iso-8859-3&quot;, and &quot;cp1252&quot;. See Encode::Supported for a list of supported encodings. May also be specified as a layer, such as &quot;:utf8&quot; or &quot;:raw&quot;. See perlio for a complete list of layers. <p>Note that it's important to specify the encoding if you have non-ASCII characters in your file. And the value to be compared against (the string argument to &quot;file_contents_eq()&quot; and the regular expression argument to &quot;file_contents_like()&quot;, for example, must be decoded to Perl's internal form. The simplest way to do so use to put</p>  <pre>  use utf8;
    </pre> <p>In your test file and write it all in &quot;UTF-8&quot;. For example:</p>  <pre>  use utf8;
  use Test::More tests =&gt; 1;
  use Test::File::Contents;
  file_contents_eq('utf8.txt',   'ååå', { encoding =&gt; 'UTF-8' });
  file_contents_eq('latin1.txt', 'ååå', { encoding =&gt; 'UTF-8' });
    </pre> </dd> 
<dt>&quot;style&quot;</dt> 
<dd>The style of diff to output in the diagnostics in the case of a failure in &quot;file_contents_eq_or_diff&quot;. The possible values are:</dd>
</dl> <dl> 
<dt>Unified</dt> 
 
<dt>Context</dt> 
 
<dt>OldStyle</dt> 
 
<dt>Table</dt> 

</dl> 
<dl> 
<dt>&quot;context&quot;</dt> 
<dd>Determines the amount of context displayed in diagnostic diff output. If you need to seem more of the area surrounding different lines, pass this option to determine how many more links you'd like to see.</dd>
</dl> <h3>Test Functions</h3>
<p><i>file_contents_eq</i></p>

<pre>  file_contents_eq $file, $string, $description;
  file_contents_eq $file, $string, { encoding =&gt; 'UTF-8' };
  file_contents_eq $file, $string, { encoding =&gt; ':bytes' }, $description;
</pre>
<p>Checks that the file's contents are equal to a string. Pass in a Unix-style file name and it will be converted for the local file system. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 

</dl>
<p>The old name for this function, &quot;file_contents_is&quot;, remains as an alias.</p>
<p><i>file_contents_eq_or_diff</i></p>

<pre>  file_contents_eq_or_diff $file, $string, $description;
  file_contents_eq_or_diff $file, $string, { encoding =&gt; 'UTF-8' };
  file_contents_eq_or_diff $file, $string, { style    =&gt; 'context' }, $description;
</pre>
<p>Like &quot;file_contents_eq()&quot;, only in the event of failure, the diagnostics will contain a diff instead of the full contents of the file. This can make it easier to test the contents of very large text files, and where only a subset of the lines are different. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 
 
<dt>&quot;style&quot;</dt> 
 
<dt>&quot;context&quot;</dt> 

</dl>
<p><i>file_contents_ne</i></p>

<pre>  file_contents_ne $file, $string, $description;
  file_contents_ne $file, $string, { encoding =&gt; 'UTF-8' };
  file_contents_ne $file, $string, { encoding =&gt; ':bytes' }, $description;
</pre>
<p>Checks that the file's contents do not equal a string. Pass in a Unix-style file name and it will be converted for the local file system. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 

</dl>
<p>The old name for this function, &quot;file_contents_isnt&quot;, remains as an alias.</p>
<p><i>file_contents_like</i></p>

<pre>  file_contents_like $file, qr/foo/, $description;
  file_contents_like $file, qr/foo/, { encoding =&gt; 'UTF-8' };
  file_contents_like $file, qr/foo/, { encoding =&gt; ':bytes' }, $description;
</pre>
<p>Checks that the contents of a file match a regular expression. The regular expression must be passed as a regular expression object created by &quot;qr//&quot;. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 

</dl>
<p><i>file_contents_unlike</i></p>

<pre>  file_contents_unlike $file, qr/foo/, $description;
  file_contents_unlike $file, qr/foo/, { encoding =&gt; 'UTF-8' };
  file_contents_unlike $file, qr/foo/, { encoding =&gt; ':bytes' }, $description;
</pre>
<p>Checks that the contents of a file <i>do not</i> match a regular expression. The regular expression must be passed as a regular expression object created by &quot;qr//&quot;. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 

</dl>
<p><i>file_md5sum_is</i></p>

<pre>  file_md5sum_is $file, $md5sum, $description;
  file_md5sum_is $file, $md5sum, { encoding =&gt; 'UTF-8' };
  file_md5sum_is $file, $md5sum, { encoding =&gt; ':bytes' }, $description;
</pre>
<p>Checks whether a file matches a given MD5 checksum. The checksum should be provided as a hex string, for example, &quot;6df23dc03f9b54cc38a0fc1483df6e21&quot;. Pass in a Unix-style file name and it will be converted for the local file system. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 
<dd>Probably not useful unless left unset or set to &quot;:raw&quot;.</dd>
</dl>
<p>The old name for this function, &quot;file_md5sum&quot;, remains as an alias.</p>
<p><i>files_eq</i></p>

<pre>  files_eq $file1, $file2, $description;
  files_eq $file1, $file2, { encoding =&gt; 'UTF-8' };
  files_eq $file1, $file2, { encoding =&gt; ':bytes' }, $description;
</pre>
<p>Tests that the contents of two files are the same. Pass in a Unix-style file name and it will be converted for the local file system. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 

</dl>
<p>The old name for this function, &quot;file_contents_identical&quot;, remains as an alias.</p>
<p><i>files_eq_or_diff</i></p>

<pre>  files_eq_or_diff $file1, $file2, $description;
  files_eq_or_diff $file1, $file2, { encoding =&gt; 'UTF-8' };
  files_eq_or_diff $file1, $file2, { style    =&gt; 'context' }, $description;
</pre>
<p>Like &quot;files_eq()&quot;, this function tests that the contents of two files are the same. Unlike &quot;files_eq()&quot;, on failure this function outputs a diff of the two files in the diagnostics. Supported options:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 
 
<dt>&quot;style&quot;</dt> 
 
<dt>&quot;context&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Kirrily Robert</p>
<p>David E. Wheeler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
