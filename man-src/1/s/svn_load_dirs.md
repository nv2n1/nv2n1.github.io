---
title: "svn_load_dirs(1)"
name: "svn_load_dirs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn_load_dirs/"
description: "svn_load_dirs – Load directories into a Subversion repository"
---

<p>svn_load_dirs – Load directories into a Subversion repository</p>
 <h2>SYNOPSIS</h2>
<pre><code>svn_load_dirs [options] svn_url svn_import_dir [directory ...]</code></pre><h2>DESCRIPTION</h2>
<p>This tool can be used for importing one or more directories into a Subversion repository. The difference from &quot;svn import&quot; is that svn_load_dirs can update an existing directory tree, and tag it properly. Only changes from the previous version will be recorded in the revision, so that you can easily apply them on another branch. For example, this is very useful for managing the upstream source when maintaining Debian packages in Subversion.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>svn_url</i></dt> 
<dd>The base Subversion URL.</dd> 
<dt><i>svn_import_dir</i></dt> 
<dd>The path relative to <i>svn_url</i> where the directories are to be imported.</dd> 
<dt><i>directory ...</i></dt> 
<dd>The directories to import. If they are not specified on the command line, they are read from standard input.</dd> 
<dt><b>-no_user_input</b></dt> 
<dd>Don't ask any questions. Assume that the answer is yes.</dd> 
<dt><b>-p</b> <i>filename</i></dt> 
<dd>Apply the properties specified in the configuration file <i>filename</i> to matching files. See below for a description of the configuration file format.</dd> 
<dt><b>-svn_username</b> <i>username</i></dt> 
<dd>Username to use when committing to the repository.</dd> 
<dt><b>-svn_password</b> <i>password</i></dt> 
<dd>Password to use when committing to the repository.</dd> 
<dt><b>-t</b> <i>tag_dir</i></dt> 
<dd>Create a tag copy in <i>tag_dir</i>, relative to <i>svn_url</i>. <i>tag_dir</i> may contain a regular expression enclosed within '@' characters. It will be replaced by the matching part from the imported directory names.</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose. Use multiple times for increased effect.</dd> 
<dt><b>-wc</b> <i>path</i></dt> 
<dd>Use the already checked out working copy at <i>path</i> instead of checking out a new working copy.  </dd>
</dl> <h2>PROPERTY CONFIGURATION FILE FORMAT</h2>
<p>The property configuration file, which is specified by the -p option, contains rules for applying properties to the imported files. It consists of lines of the following format:</p>
<p><i>regular_expression	control	property_name	property_value</i></p>
<p>The meaning of the fields are:</p>
<dl> 
<dt><i>regular_expression</i></dt> 
<dd>A Perl-style regular expression matching the files to apply this rule to.</dd> 
<dt><i>control</i></dt> 
<dd>Either &quot;break&quot; or &quot;cont&quot;. If set to &quot;break&quot;, processing of the current file will stop if this rule matches. If set to &quot;cont&quot;, processing will continue. The latter can be used to set multiple properties for one file.</dd> 
<dt><i>property_name</i></dt> 
<dd>(Optional) The name of the property to set.</dd> 
<dt><i>property_value</i></dt> 
<dd>(Optional) Set the property to this value.</dd>
</dl>
<p>The last two fields may be omitted, in which case the rule will not set any properties. This is useful for excluding certain files from subsequent rules.</p>
<p>You need to quote the <i>regular_expression</i>, <i>property_name</i> and <i>property_value</i> fields with double quotes ('&quot;') if you have whitespace in them. Single and double quotes can be escaped with backslash ('\').</p>
 <h2>EXAMPLES</h2>
<p>For example, to import the contents of the foo-1.3 directory into the upstream/current directory of the foo repository:</p>
<p>svn_load_dirs svn+ssh://svn.example.org/svn/foo upstream/current foo-1.3</p>
<p>A tag can also be added automatically using the -t option:</p>
<p>svn_load_dirs svn+ssh://svn.example.org/svn/foo -t 'upstream/@\d+\.\w+@' upstream/current foo-1.3</p>
<p>Here's an example of a property configuration file:</p>
<p>\.doc$			break	svn:mime-type	application/msword <br/> \.ds(p|w)$		break	svn:eol-style	CRLF <br/> \.dos2unix-eol\.sh$	break <br/> .*   			break	svn:eol-style	native</p>
<p>This example specifies that .doc files are to be treated as binary files, that .dsp and .dsw files have their line ending characters kept, and that all other files except dos2unix-eol.sh have their line endings converted to the native style.</p>
 <h2>SEE ALSO</h2>
<p>/usr/share/doc/subversion-tools/svn_load_dirs.README.gz</p>
<p><b><a href="/docs/linux/man/1-svn/">svn</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Per Olofsson &lt;pelle@dsv.su.se&gt; for the Debian distribution (but may be used by others). Some parts were taken from the README.</p>
