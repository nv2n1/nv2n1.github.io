---

title: "ttree(1)"
name: "ttree"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttree/"
description: "Template::Tools::ttree – Process entire directory trees of templates"
---

<p>Template::Tools::ttree – Process entire directory trees of templates</p> <h2>SYNOPSIS</h2>
<pre><code>    ttree [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ttree</i> script is used to process entire directory trees containing template files. The resulting output from processing each file is then written to a corresponding file in a destination directory. The script compares the modification times of source and destination files (where they already exist) and processes only those files that have been modified. In other words, it is the equivalent of 'make' for the Template Toolkit.</p>
<p>It supports a number of options which can be used to configure behaviour, define locations and set Template Toolkit options. The script first reads the <i>.ttreerc</i> configuration file in the HOME directory, or an alternative file specified in the TTREERC environment variable. Then, it processes any command line arguments, including any additional configuration files specified via the &quot;-f&quot; (file) option.</p> <h3>The <i>.ttreerc</i> Configuration File</h3>
<p>When you run <i>ttree</i> for the first time it will ask you if you want it to create a <i>.ttreerc</i> file for you. This will be created in your home directory.</p>

<pre>    $ ttree
    Do you want me to create a sample '.ttreerc' file for you?
    (file: /home/abw/.ttreerc)   [y/n]: y
    /home/abw/.ttreerc created.  Please edit accordingly and re-run ttree
</pre>
<p>The purpose of this file is to set any <i>global</i> configuration options that you want applied <i>every</i> time <i>ttree</i> is run. For example, you can use the &quot;ignore&quot; and &quot;copy&quot; / &quot;link&quot; options to provide regular expressions that specify which files should be ignored and which should be copied or linked rather than being processed as templates. You may also want to set flags like &quot;verbose&quot; and &quot;recurse&quot; according to your preference.</p>
<p>A minimal <i>.ttreerc</i>:</p>

<pre>    # ignore these files
    ignore = \b(CVS|RCS)\b
    ignore = ^#
    ignore = ~$
    # copy these files
    copy   = \.(gif|png|jpg|pdf)$
    # recurse into directories
    recurse
    # provide info about what's going on
    verbose
</pre>
<p>In most cases, you'll want to create a different <i>ttree</i> configuration file for each project you're working on. The &quot;cfg&quot; option allows you to specify a directory where <i>ttree</i> can find further configuration files.</p>

<pre>    cfg = /home/abw/.ttree
</pre>
<p>The &quot;-f&quot; command line option can be used to specify which configuration file should be used. You can specify a filename using an absolute or relative path:</p>

<pre>    $ ttree -f /home/abw/web/example/etc/ttree.cfg
    $ ttree -f ./etc/ttree.cfg
    $ ttree -f ../etc/ttree.cfg
</pre>
<p>If the configuration file does not begin with &quot;/&quot; or &quot;.&quot; or something that looks like a MS-DOS absolute path (e.g. &quot;C:\\etc\\ttree.cfg&quot;) then <i>ttree</i> will look for it in the directory specified by the &quot;cfg&quot; option.</p>

<pre>    $ ttree -f test1          # /home/abw/.ttree/test1
</pre>
<p>The &quot;cfg&quot; option can only be used in the <i>.ttreerc</i> file. All the other options can be used in the <i>.ttreerc</i> or any other <i>ttree</i> configuration file. They can all also be specified as command line options.</p>
<p>Remember that <i>.ttreerc</i> is always processed <i>before</i> any configuration file specified with the &quot;-f&quot; option. Certain options like &quot;lib&quot; can be used any number of times and accumulate their values.</p>
<p>For example, consider the following configuration files:</p>
<p><i>/home/abw/.ttreerc</i>:</p>

<pre>    cfg = /home/abw/.ttree
    lib = /usr/local/tt2/templates
</pre>
<p><i>/home/abw/.ttree/myconfig</i>:</p>

<pre>    lib = /home/abw/web/example/templates/lib
</pre>
<p>When <i>ttree</i> is invoked as follows:</p>

<pre>    $ ttree -f myconfig
</pre>
<p>the &quot;lib&quot; option will be set to the following directories:</p>

<pre>    /usr/local/tt2/templates
    /home/abw/web/example/templates/lib
</pre>
<p>Any templates located under <i>/usr/local/tt2/templates</i> will be used in preference to those located under <i>/home/abw/web/example/templates/lib</i>. This may be what you want, but then again, it might not. For this reason, it is good practice to keep the <i>.ttreerc</i> as simple as possible and use different configuration files for each <i>ttree</i> project.</p> <h3>Directory Options</h3>
<p>The &quot;src&quot; option is used to define the directory containing the source templates to be processed. It can be provided as a command line option or in a configuration file as shown here:</p>

<pre>    src = /home/abw/web/example/templates/src
</pre>
<p>Each template in this directory typically corresponds to a single web page or other document.</p>
<p>The &quot;dest&quot; option is used to specify the destination directory for the generated output.</p>

<pre>    dest = /home/abw/web/example/html
</pre>
<p>The &quot;lib&quot; option is used to define one or more directories containing additional library templates. These templates are not documents in their own right and typically comprise of smaller, modular components like headers, footers and menus that are incorporated into pages templates.</p>

<pre>    lib = /home/abw/web/example/templates/lib
    lib = /usr/local/tt2/templates
</pre>
<p>The &quot;lib&quot; option can be used repeatedly to add further directories to the search path.</p>
<p>A list of templates can be passed to <i>ttree</i> as command line arguments.</p>

<pre>    $ ttree foo.html bar.html
</pre>
<p>It looks for these templates in the &quot;src&quot; directory and processes them through the Template Toolkit, using any additional template components from the &quot;lib&quot; directories. The generated output is then written to the corresponding file in the &quot;dest&quot; directory.</p>
<p>If <i>ttree</i> is invoked without explicitly specifying any templates to be processed then it will process every file in the &quot;src&quot; directory. If the &quot;-r&quot; (recurse) option is set then it will additionally iterate down through sub-directories and process and other template files it finds therein.</p>

<pre>    $ ttree -r
</pre>
<p>If a template has been processed previously, <i>ttree</i> will compare the modification times of the source and destination files. If the source template (or one it is dependant on) has not been modified more recently than the generated output file then <i>ttree</i> will not process it. The <i>-a</i> (all) option can be used to force <i>ttree</i> to process all files regardless of modification time.</p>

<pre>    $ tree -a
</pre>
<p>Any templates explicitly named as command line argument are always processed and the modification time checking is bypassed.</p> <h3>File Options</h3>
<p>The &quot;ignore&quot;, &quot;copy&quot;, &quot;link&quot; and &quot;accept&quot; options are used to specify Perl regexen to filter file names. Files that match any of the &quot;ignore&quot; options will not be processed. Remaining files that match any of the &quot;copy&quot; or &quot;link&quot; regexen will be copied or linked to the destination directory. Files that reside in any of the &quot;copy_dir&quot; <br/> directories are also copied. Remaining files that then match any of the &quot;accept&quot; criteria are then processed via the Template Toolkit. If no &quot;accept&quot; parameter is specified then all files will be accepted for processing if not already copied or ignored.</p>

<pre>    # ignore these files
    ignore = \b(CVS|RCS)\b
    ignore = ^#
    ignore = ~$
    # copy these files
    copy   = \.(gif|png|jpg|pdf)$
    # accept only .tt2 templates
    accept = \.tt2$
</pre>
<p>The &quot;suffix&quot; option is used to define mappings between the file extensions for source templates and the generated output files. The following example specifies that source templates with a &quot;.tt2&quot; suffix should be output as &quot;.html&quot; files:</p>

<pre>    suffix tt2=html
</pre>
<p>Or on the command line,</p>

<pre>    --suffix tt2=html
</pre>
<p>You can provide any number of different suffix mappings by repeating this option.</p>
<p>The &quot;binmode&quot; option is used to set the encoding of the output file. For example use &quot;--binmode=:utf8&quot; to set the output format to unicode.</p> <h3>Template Dependencies</h3>
<p>The &quot;depend&quot; and &quot;depend_file&quot; options allow you to specify how any given template file depends on another file or group of files. The &quot;depend&quot; option is used to express a single dependency.</p>

<pre>  $ ttree --depend foo=bar,baz
</pre>
<p>This command line example shows the &quot;--depend&quot; option being used to specify that the <i>foo</i> file is dependant on the <i>bar</i> and <i>baz</i> templates. This option can be used many time on the command line:</p>

<pre>  $ ttree --depend foo=bar,baz --depend crash=bang,wallop
</pre>
<p>or in a configuration file:</p>

<pre>  depend foo=bar,baz
  depend crash=bang,wallop
</pre>
<p>The file appearing on the left of the &quot;=&quot; is specified relative to the &quot;src&quot; or &quot;lib&quot; directories. The file(s) appearing on the right can be specified relative to any of these directories or as absolute file paths.</p>
<p>For example:</p>

<pre>  $ ttree --depend foo=bar,/tmp/baz
</pre>
<p>To define a dependency that applies to all files, use &quot;*&quot; on the left of the &quot;=&quot;.</p>

<pre>  $ ttree --depend *=header,footer
</pre>
<p>or in a configuration file:</p>

<pre>  depend *=header,footer
</pre>
<p>Any templates that are defined in the &quot;pre_process&quot;, &quot;post_process&quot;, &quot;process&quot; or &quot;wrapper&quot; options will automatically be added to the list of global dependencies that apply to all templates.</p>
<p>The &quot;depend_file&quot; option can be used to specify a file that contains dependency information.</p>

<pre>    $ ttree --depend_file=/home/abw/web/example/etc/ttree.dep
</pre>
<p>Here is an example of a dependency file:</p>

<pre>   # This is a comment. It is ignored.
   index.html: header footer menubar
   header: titlebar hotlinks
   menubar: menuitem
   # spanning multiple lines with the backslash
   another.html: header footer menubar \
   sidebar searchform
</pre>
<p>Lines beginning with the &quot;#&quot; character are comments and are ignored. Blank lines are also ignored. All other lines should provide a filename followed by a colon and then a list of dependant files separated by whitespace, commas or both. Whitespace around the colon is also optional. Lines ending in the &quot;\&quot; character are continued onto the following line.</p>
<p>Files that contain spaces can be quoted. That is only necessary for files after the colon (':'). The file before the colon may be quoted if it contains a colon.</p>
<p>As with the command line options, the &quot;*&quot; character can be used as a wildcard to specify a dependency for all templates.</p>

<pre>    * : config,header
</pre> <h3>Template Toolkit Options</h3>
<p><i>ttree</i> also provides access to the usual range of Template Toolkit options. For example, the &quot;--pre_chomp&quot; and &quot;--post_chomp&quot; <i>ttree</i> options correspond to the &quot;PRE_CHOMP&quot; and &quot;POST_CHOMP&quot; options.</p>
<p>Run &quot;ttree -h&quot; for a summary of the options available.</p> <h2>AUTHORS</h2>
<p>Andy Wardley &lt;abw@andywardley.com&gt;</p>
<p>&lt;http://www.andywardley.com/&gt;</p>
<p>With contributions from Dylan William Hardison (support for dependencies), Bryce Harrington (&quot;absolute&quot; and &quot;relative&quot; options), Mark Anderson (&quot;suffix&quot; and &quot;debug&quot; options), Harald Joerg and Leon Brocard who gets everywhere, it seems.</p> <h2>VERSION</h2>
<p>2.68, distributed as part of the Template Toolkit version 2.19, released on 27 April 2007.</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 1996-2007 Andy Wardley.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>tpage</p>
