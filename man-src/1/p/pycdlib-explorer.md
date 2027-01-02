---
title: "pycdlib-explorer(1)"
name: "pycdlib-explorer"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pycdlib-explorer/"
description: "pycdlib-explorer – tool to examine and modify ISOs using pycdlib"
---

<p>pycdlib-explorer – tool to examine and modify ISOs using pycdlib</p>
 <h2>SYNOPSIS</h2>
<pre><code>pycdlib-explorer &lt;iso-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is a tool to examine and modify existing ISO files on disk. Using this tool, the files, directories, and metadata on an ISO can be examined, new files can be added, and old files can be deleted. Note that due to the nature of the ISO standard, files or directories on the ISO cannot be modified in place in a general way. To accomplish this, remove the file and then re-add it with new contents.</p>
<p>The commands that change the contents of the ISO only modify the in-memory copy. Changes are written out to a new ISO file when the <b>write</b> command is issued.</p>
<p>pycdlib-explorer has no command-line options; instead, it is controlled entirely at runtime through commands. The following section describes the available commands in pycdlib-explorer.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>add_file &lt;iso_path&gt; &lt;src_filename&gt; [rr_name=&lt;rr_name&gt;] [joliet_path=&lt;joliet_path&gt;]</b></dt> 
<dd>Add the contents of <b>src_filename</b> to the ISO at the location specified in <b>iso_path</b>. If the ISO is a Rock Ridge ISO, <b>rr_name</b> must be specified; otherwise, it must not be. If the ISO is not a Joliet ISO, <b>joliet_path</b> must not be specified. If the ISO is a Joliet ISO, <b>joliet_path</b> is optional, but highly recommended to supply.</dd> 
<dt><b>cd &lt;iso_dir&gt;</b></dt> 
<dd>Change the current working directory to relative or absolute ISO path <b>iso_dir</b>.</dd> 
<dt><b>cwd</b></dt> 
<dd>Show the current working directory.</dd> 
<dt><b>exit</b></dt> 
<dd>Exit out of pycdlib-explorer.</dd> 
<dt><b>get &lt;iso_file&gt; &lt;out_file&gt;</b></dt> 
<dd>Copy the contents of the relative or absolute ISO path <b>iso_file</b> into <b>out_file</b>.</dd> 
<dt><b>help</b></dt> 
<dd>Print the available commands. Use &quot;help &lt;cmd&gt;&quot; for a more detailed description of the commands, including the command-line arguments they require.</dd> 
<dt><b>ls</b></dt> 
<dd>Show the contents of the current working directory. The format of the output is: TYPE(F=file, D=directory) NAME.</dd> 
<dt><b>mkdir &lt;iso_path&gt; [rr_name=&lt;rr_name&gt;] [joliet_path=&lt;joliet_path&gt;]</b></dt> 
<dd>Make a new directory called <b>iso_path</b>. If the ISO is a Rock Ridge ISO, <b>rr_name</b> must be specified; otherwise, it must not be. If the ISO is not a Joliet ISO, <b>joliet_path</b> must not be specified. If the ISO is a Joliet ISO, <b>joliet_path</b> is optional, but highly recommended to supply.</dd> 
<dt><b>print_mode [iso9660|rr|joliet|udf]</b></dt> 
<dd>Change which 'mode' of filenames are printed out. There are four main modes: ISO9660 (iso9660, the default), Rock Ridge (rr), Joliet (joliet), and UDF (udf). The original iso9660 mode only allows filenames of 8 characters, plus 3 for the extension. The Rock Ridge extensions allow much longer filenames and much deeper directory structures. The Joliet extensions also allow longer filenames and deeper directory structures, but in an entirely different context (though in most circumstances, the Joliet context will mirror the ISO9660/Rock Ridge context). The UDF Bridge extensions add an entirely parallel UDF context to the ISO as well. Any given ISO will always have ISO9660 mode, but may have any combination of Rock Ridge, Joliet, and UDF (including none of them). Running this command with no arguments prints out the current mode. Passing 'iso9660' as an argument sets it to the original ISO9660 mode. Passing 'rr' as an argument sets it to Rock Ridge mode. Passing 'joliet' as an argument sets it to Joliet mode. Passing 'udf' as an argument sets it to UDF mode.</dd> 
<dt><b>quit</b></dt> 
<dd>Exit out of pycdlib-explorer.</dd> 
<dt><b>rm_file &lt;iso_path&gt;</b></dt> 
<dd>Remove the file named <b>iso_path</b> from the ISO. Note that this must be a file; to remove a directory, use <b>rmdir</b>.</dd> 
<dt><b>rmdir &lt;iso_path&gt;</b></dt> 
<dd>Remove the directory named <b>iso_path</b> from the ISO. Note that this must be a directory; to remove a file, use <b>rm_file</b>.</dd> 
<dt><b>tree</b></dt> 
<dd>List the contents of the ISO in a tree-like format, similar to the bash <b>tree</b> command.</dd> 
<dt><b>write &lt;out_file&gt;</b></dt> 
<dd>Write a valid ISO9660 file out to <b>out_file</b>, taking into account any changes made while running the program. This is also sometimes referred to as &quot;mastering&quot; the ISO. Note that the <b>out_file</b> must NOT be the same file as the input file, or the resulting ISO will not work properly.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>pycdlib-extract-files(1), pycdlib-genisoimage(1)</p>
 <h2>AUTHOR</h2>
<p>Chris Lalancette &lt;clalancette@gmail.com&gt;</p>
