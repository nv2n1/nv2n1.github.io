---
title: "ExtUtils::MM_VMS(3)"
name: "extutils-mm_vms"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_vms/"
description: "ExtUtils::MM_VMS – methods to override UN*X behaviour in ExtUtils::MakeMaker"
---

<p>ExtUtils::MM_VMS – methods to override UN*X behaviour in ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code>  Do not use this directly.
  Instead, use ExtUtils::MM and it will figure out which MM_*
  class to use for you.</code></pre><h2>DESCRIPTION</h2>
<p>See ExtUtils::MM_Unix for a documentation of the methods provided there. This package overrides the implementation of these methods, not the semantics.</p> <h3>Methods always loaded</h3>
<dl> 
<dt>wraplist</dt> 
<dd>Converts a list into a string wrapped at approximately 80 columns.</dd>
</dl> <h3>Methods</h3>
<p>Those methods which override default MM_Unix methods are marked &quot;(override)&quot;, while methods unique to MM_VMS are marked &quot;(specific)&quot;. For overridden methods, documentation is limited to an explanation of why this method overrides the MM_Unix method; see the ExtUtils::MM_Unix documentation for more details.</p>
<dl> 
<dt>guess_name (override)</dt> 
<dd>Try to determine name of extension being built. We begin with the name of the current directory. Since VMS filenames are case-insensitive, however, we look for a <i>.pm</i> file whose name matches that of the current directory (presumably the 'main' <i>.pm</i> file for this extension), and try to find a &quot;package&quot; statement from which to obtain the Mixed::Case package name.</dd> 
<dt>find_perl (override)</dt> 
<dd>Use VMS file specification syntax and CLI commands to find and invoke Perl images.</dd> 
<dt>_fixin_replace_shebang (override)</dt> 
<dd>Helper routine for MM-&gt;<b>fixin()</b>, overridden because there's no such thing as an actual shebang line that will be interpreted by the shell, so we just prepend $Config{startperl} and preserve the shebang line argument for any switches it may contain.</dd> 
<dt>maybe_command (override)</dt> 
<dd>Follows VMS naming conventions for executable files. If the name passed in doesn't exactly match an executable file, appends <i>.Exe</i> (or equivalent) to check for executable image, and <i>.Com</i> to check for DCL procedure. If this fails, checks directories in DCL$PATH and finally <i>Sys$System:</i> for an executable file having the name specified, with or without the <i>.Exe</i>-equivalent suffix.</dd> 
<dt>pasthru (override)</dt> 
<dd>The list of macro definitions to be passed through must be specified using the /MACRO qualifier and must not add another /DEFINE qualifier. We prepend our own comma here to the contents of $(PASTHRU_DEFINE) because it is often empty and a comma always present in CCFLAGS would generate a missing qualifier value error.</dd> 
<dt>pm_to_blib (override)</dt> 
<dd>VMS wants a dot in every file so we can't have one called 'pm_to_blib', it becomes 'pm_to_blib.' and MMS/K isn't smart enough to know that when you have a target called 'pm_to_blib' it should look for 'pm_to_blib.'. <p>So in VMS its pm_to_blib.ts.</p> </dd> 
<dt>perl_script (override)</dt> 
<dd>If name passed in doesn't specify a readable file, appends <i>.com</i> or <i>.pl</i> and tries again, since it's customary to have file types on all files under VMS.</dd> 
<dt>replace_manpage_separator</dt> 
<dd>Use as separator a character which is legal in a VMS-syntax file name.</dd> 
<dt>init_DEST</dt> 
<dd>(override) Because of the difficulty concatenating VMS filepaths we must pre-expand the DEST* variables.</dd> 
<dt>init_DIRFILESEP</dt> 
<dd>No separator between a directory path and a filename on VMS.</dd> 
<dt>init_main (override)</dt> 
 
<dt>init_tools (override)</dt> 
<dd>Provide VMS-specific forms of various utility commands. <p>Sets DEV_NULL to nothing because I don't know how to do it on VMS.</p> <p>Changes EQUALIZE_TIMESTAMP to set revision date of target file to one second later than source file, since MMK interprets precisely equal revision dates for a source and target file as a sign that the target needs to be updated.</p> </dd> 
<dt>init_platform (override)</dt> 
<dd>Add PERL_VMS, MM_VMS_REVISION and MM_VMS_VERSION. <p>MM_VMS_REVISION is for backwards compatibility before MM_VMS had a $VERSION.</p> </dd> 
<dt>platform_constants</dt> 
 
<dt>init_VERSION (override)</dt> 
<dd>Override the *DEFINE_VERSION macros with VMS semantics. Translate the MAKEMAKER filepath to VMS style.</dd> 
<dt>constants (override)</dt> 
<dd>Fixes up numerous file and directory macros to insure VMS syntax regardless of input syntax. Also makes lists of files comma-separated.</dd> 
<dt>special_targets</dt> 
<dd>Clear the default .SUFFIXES and put in our own list.</dd> 
<dt>cflags (override)</dt> 
<dd>Bypass shell script and produce qualifiers for CC directly (but warn user if a shell script for this extension exists). Fold multiple /Defines into one, since some C compilers pay attention to only one instance of this qualifier on the command line.</dd> 
<dt>const_cccmd (override)</dt> 
<dd>Adds directives to point C preprocessor to the right place when handling #include &lt;sys/foo.h&gt; directives. Also constructs CC command line a bit differently than MM_Unix method.</dd> 
<dt>tools_other (override)</dt> 
<dd>Throw in some dubious extra macros for Makefile args. <p>Also keep around the old $(SAY) macro in case somebody's using it.</p> </dd> 
<dt>init_dist (override)</dt> 
<dd>VMSish defaults for some values.  <pre>  macro         description                     default
  ZIPFLAGS      flags to pass to ZIP            -Vu
  COMPRESS      compression command to          gzip
                use for tarfiles
  SUFFIX        suffix to put on                -gz
                compressed files
  SHAR          shar command to use             vms_share
  DIST_DEFAULT  default target to use to        tardist
                create a distribution
  DISTVNAME     Use VERSION_SYM instead of      $(DISTNAME)-$(VERSION_SYM)
                VERSION for the name
    </pre> </dd> 
<dt>c_o (override)</dt> 
<dd>Use VMS syntax on command line. In particular, $(DEFINE) and $(PERL_INC) have been pulled into $(CCCMD). Also use MM[SK] macros.</dd> 
<dt>xs_c (override)</dt> 
<dd>Use MM[SK] macros.</dd> 
<dt>xs_o (override)</dt> 
<dd>Use MM[SK] macros, and VMS command line for C compiler.</dd> 
<dt>_xsbuild_replace_macro (override)</dt> 
<dd>There is no simple replacement possible since a qualifier and all its subqualifiers must be considered together, so we use our own utility routine for the replacement.</dd> 
<dt>_xsbuild_value (override)</dt> 
<dd>Convert the extension spec to Unix format, as that's what will match what's in the XSBUILD data structure.</dd> 
<dt>dlsyms (override)</dt> 
<dd>Create VMS linker options files specifying universal symbols for this extension's shareable image(s), and listing other shareable images or libraries to which it should be linked.</dd> 
<dt>xs_obj_opt</dt> 
<dd>Override to fixup -o flags.</dd> 
<dt>dynamic_lib (override)</dt> 
<dd>Use VMS Link command.</dd> 
<dt>xs_make_static_lib (override)</dt> 
<dd>Use VMS commands to manipulate object library.</dd> 
<dt>static_lib_pure_cmd (override)</dt> 
<dd>Use VMS commands to manipulate object library.</dd> 
<dt>xs_static_lib_is_xs</dt> 
 
<dt>extra_clean_files</dt> 
<dd>Clean up some OS specific files. Plus the temp file used to shorten a lot of commands. And the name mangler database.</dd> 
<dt>zipfile_target</dt> 
 
<dt>tarfile_target</dt> 
 
<dt>shdist_target</dt> 
<dd>Syntax for invoking shar, tar and zip differs from that for Unix.</dd> 
<dt>install (override)</dt> 
<dd>Work around DCL's 255 character limit several times,and use VMS-style command line quoting in a few cases.</dd> 
<dt>perldepend (override)</dt> 
<dd>Use VMS-style syntax for files; it's cheaper to just do it directly here than to have the MM_Unix method call &quot;catfile&quot; repeatedly. Also, if we have to rebuild Config.pm, use MM[SK] to do it.</dd> 
<dt>makeaperl (override)</dt> 
<dd>Undertake to build a new set of Perl images using VMS commands. Since VMS does dynamic loading, it's not necessary to statically link each extension into the Perl image, so this isn't the normal build path. Consequently, it hasn't really been tested, and may well be incomplete.</dd> 
<dt>maketext_filter (override)</dt> 
<dd>Ensure that colons marking targets are preceded by space, in order to distinguish the target delimiter from a colon appearing as part of a filespec.</dd> 
<dt>prefixify (override)</dt> 
<dd>prefixifying on VMS is simple. Each should simply be:  <pre>    perl_root:[some.dir]
    </pre> <p>which can just be converted to:</p>  <pre>    volume:[your.prefix.some.dir]
    </pre> <p>otherwise you get the default layout.</p> <p>In effect, your search prefix is ignored and $Config{vms_prefix} is used instead.</p> </dd> 
<dt>cd</dt> 
 
<dt>oneliner</dt> 
 
<dt><b>echo</b></dt> 
<dd>perl trips up on &quot;&lt;foo&gt;&quot; thinking it's an input redirect. So we use the native Write command instead. Besides, it's faster.</dd> 
<dt>quote_literal</dt> 
 
<dt>escape_dollarsigns</dt> 
<dd>Quote, don't escape.</dd> 
<dt>escape_all_dollarsigns</dt> 
<dd>Quote, don't escape.</dd> 
<dt>escape_newlines</dt> 
 
<dt>max_exec_len</dt> 
<dd>256 characters.</dd> 
<dt>init_linker</dt> 
 
<dt>catdir (override)</dt> 
 
<dt>catfile (override)</dt> 
<dd>Eliminate the macros in the output to the MMS/MMK file. <p>(File::Spec::VMS used to do this for us, but it's being removed)</p> </dd> 
<dt>eliminate_macros</dt> 
<dd>Expands MM[KS]/Make macros in a text string, using the contents of identically named elements of %$self, and returns the result as a file specification in Unix syntax. <p>NOTE: This is the canonical version of the method. The version in File::Spec::VMS is deprecated.</p> </dd> 
<dt>fixpath</dt> 
<dd> <pre>   my $path = $mm-&gt;fixpath($path);
   my $path = $mm-&gt;fixpath($path, $is_dir);
    </pre> <p>Catchall routine to clean up problem MM[SK]/Make macros. Expands macros in any directory specification, in order to avoid juxtaposing two VMS-syntax directories when MM[SK] is run. Also expands expressions which are all macro, so that we can tell how long the expansion is, and avoid overrunning DCL's command buffer when MM[KS] is running.</p> <p><b>fixpath()</b> checks to see whether the result matches the name of a directory in the current default directory and returns a directory or file specification accordingly. $is_dir can be set to true to force <b>fixpath()</b> to consider the path to be a directory or false to force it to be a file.</p> <p>NOTE: This is the canonical version of the method. The version in File::Spec::VMS is deprecated.</p> </dd> 
<dt>os_flavor</dt> 
<dd>VMS is VMS.</dd> 
<dt>is_make_type (override)</dt> 
<dd>None of the make types being checked for is viable on VMS, plus our $self-&gt;{MAKE} is an unexpanded (and unexpandable) macro whose value is known only to the make utility itself.</dd> 
<dt>make_type (override)</dt> 
<dd>Returns a suitable string describing the type of makefile being written.</dd>
</dl> <h2>AUTHOR</h2>
<p>Original author Charles Bailey <i>bailey@newman.upenn.edu</i></p>
<p>Maintained by Michael G Schwern <i>schwern@pobox.com</i></p>
<p>See ExtUtils::MakeMaker for patching and contact information.</p>
