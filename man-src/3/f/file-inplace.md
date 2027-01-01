---
title: "File::Inplace(3)"
name: "file-inplace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-inplace/"
description: "File::Inplace – Perl module for in-place editing of files"
---

<p>File::Inplace – Perl module for in-place editing of files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Inplace;
  my $editor = new File::Inplace(file =&gt; "file.txt");
  while (my ($line) = $editor-&gt;next_line) {
    $editor-&gt;replace_line(reverse $line);
  }
  $editor-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>File::Inplace is a perl module intended to ease the common task of editing a file in-place. Inspired by variations of perl's -i option, this module is intended for somewhat more structured and reusable editing than command line perl typically allows. File::Inplace endeavors to guarantee file integrity; that is, either all of the changes made will be saved to the file, or none will. It also offers functionality such as backup creation, automatic field splitting per-line, automatic chomping/unchomping, and aborting edits partially through without affecting the original file.</p> <h2>CONSTRUCTOR</h2>
<p>File::Inplace offers one constructor that accepts a number of parameters, one of which is required.</p>
<dl> 
<dt>File::Inplace-&gt;new(file =&gt; &quot;filename&quot;, ...)</dt> 

</dl> <dl> 
<dt>file</dt> 
<dd>The one required parameter. This is the name of the file to edit.</dd> 
<dt>suffix</dt> 
<dd>The suffix for backup files. If not specified, no backups are made.</dd> 
<dt>chomp</dt> 
<dd>If set to zero, then automatic chomping will not be performed. Newlines (actually, the contents of $/) will remain in strings returned from &quot;next_line&quot;. Additionally, the contents of $/ will not be appended when replacing lines.</dd> 
<dt>regex</dt> 
<dd>If specified, then each line will be split by this parameter when using &quot;next_line_split&quot; method. If unspecified, then this defaults to \s+.</dd> 
<dt>separator</dt> 
<dd>The default character used to join each line when replace_line is invoked with a list instead of a single value. Defaults to a single space.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>$editor-&gt;next_line ()</dt> 
<dd>In scalar context, it returns the next line of the input file, or undef if there is no line. In an array context, it returns a single value of the line, or an empty list if there is no line.</dd> 
<dt>$editor-&gt;replace_line (value)</dt> 
<dd>Replaces the current line in the output file with the specified value. If passed a list, then each valie is joined by the &quot;separator&quot; specified at construction time.</dd> 
<dt>$editor-&gt;next_line_split ()</dt> 
<dd>Line &quot;next_line&quot;, except splits based on the &quot;regex&quot; specified in the constructor.</dd> 
<dt>$editor-&gt;has_lines ()</dt> 
<dd>Returns true if the file contains any further lines.</dd> 
<dt>$editor-&gt;all_lines ()</dt> 
<dd>Returns an array of all lines in the file being edited.</dd> 
<dt>$editor-&gt;replace_all_lines (@lines)</dt> 
<dd>Replaces <b>all</b> remaining lines in the file with the specified @lines.</dd> 
<dt>$editor-&gt;commit ()</dt> 
<dd>Completes the edit operation and saves the changes to the edited file.</dd> 
<dt>$editor-&gt;rollback ()</dt> 
<dd>Aborts the edit process.</dd> 
<dt>$editor-&gt;commit_to_backup ()</dt> 
<dd>Saves edits to the backup file instead of the original file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chip Turner, &lt;chipt@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Chip Turner</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.6.0 or, at your option, any later version of Perl 5 you may have available.</p>
