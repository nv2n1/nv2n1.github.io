---
title: "fix_include(1)"
name: "fix_include"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fix_include/"
description: "fix_includes.py – manual page for fix_includes.py 6.0-2"
---

<p>fix_includes.py – manual page for fix_includes.py 6.0-2</p> <h2>SYNOPSIS</h2>
<pre><code>fix_includes.py [options] [filename] ... &lt; &lt;output from include-what-you-use script&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>OR fix_includes.py <b>-s</b> [other options] &lt;filename&gt; ...</dd>
</dl>
<p>fix_includes.py reads the output from the include-what-you-use script on stdin <b>--</b> run with <b>--v</b>=<i>1</i> (default) verbose or above <b>--</b> and, unless <b>--sort_only</b> or <b>--dry_run</b> is specified, modifies the files mentioned in the output, removing their old #include lines and replacing them with the lines given by the include_what_you_use script. It also sorts the #include and forward-declare lines.</p>
<p>All files mentioned in the include-what-you-use script are modified, unless filenames are specified on the commandline, in which case only those files are modified.</p>
<p>The exit code is the number of files that were modified (or that would be modified if <b>--dry_run</b> was specified) unless that number exceeds 100, in which case 100 is returned.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b>, <b>--blank_lines</b></dt> 
<dd>Put a blank line between primary header file and C/C++ system #includes, and another blank line between system #includes and google #includes [default]</dd>
</dl>
<p><b>--noblank_lines</b></p>
<dl> 
<dt><b>--comments</b></dt> 
<dd>Put comments after the #include lines</dd>
</dl>
<p><b>--nocomments</b></p>
<dl> 
<dt><b>--safe_headers</b></dt> 
<dd>Do not remove unused #includes/fwd-declares from header files; just add new ones [default]</dd>
</dl>
<p><b>--nosafe_headers</b></p>
<dl> 
<dt><b>-s</b>, <b>--sort_only</b></dt> 
<dd>Just sort #includes of files listed on cmdline; do not add or remove any #includes</dd> 
<dt><b>-n</b>, <b>--dry_run</b></dt> 
<dd>Do not actually edit any files; just print diffs. Return code is 0 if no changes are needed, else min(the number of files that would be modified, 100)</dd> 
<dt><b>--ignore_re</b>=<i>IGNORE_RE</i></dt> 
<dd>fix_includes.py will skip editing any file whose name matches this regular expression.</dd> 
<dt><b>--separate_project_includes</b>=<i>SEPARATE_PROJECT_INCLUDES</i></dt> 
<dd>Sort #includes for current project separately from all other #includes. This flag specifies the root directory of the current project. If the value is &quot;&lt;tld&gt;&quot;, #includes that share the same top-level directory are assumed to be in the same project. If not specified, project #includes will be sorted with other non-system #includes.</dd> 
<dt><b>--invoking_command_line</b>=<i>INVOKING_COMMAND_LINE</i></dt> 
<dd>Internal flag used by iwyu.py, It should be the command line used to invoke iwyu.py</dd> 
<dt><b>-m</b>, <b>--keep_iwyu_namespace_format</b></dt> 
<dd>Keep forward-declaration namespaces in IWYU format, eg. namespace n1 { namespace n2 { class c1; } }. Do not convert to &quot;normalized&quot; Google format: namespace n1 {\nnamespace n2 {\n class c1;\n}\n}.</dd>
</dl>
<p><b>--nokeep_iwyu_namespace_format</b></p>
