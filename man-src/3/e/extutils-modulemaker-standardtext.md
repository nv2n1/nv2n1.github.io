---
title: "ExtUtils::ModuleMaker::StandardText(3)"
name: "extutils-modulemaker-standardtext"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-modulemaker-standardtext/"
description: "ExtUtils::ModuleMaker::StandardText – Methods used within ExtUtils::ModuleMaker"
---

<p>ExtUtils::ModuleMaker::StandardText – Methods used within ExtUtils::ModuleMaker</p> <h2>DESCRIPTION</h2>
<p>The methods described below are 'quasi-private' methods which are called by the publicly available methods of ExtUtils::ModuleMaker and ExtUtils::ModuleMaker::Interactive. They are 'quasi-private' in the sense that they are not intended to be called by the everyday user of ExtUtils::ModuleMaker. Nothing prevents a user from calling these methods, but they are documented here primarily so that users writing plug-ins for ExtUtils::ModuleMaker's standard text will know what methods need to be subclassed.</p>
<p>The methods below are called in &quot;ExtUtils::ModuleMaker::complete_build()&quot; but not in that same package's &quot;new()&quot;. For methods called in &quot;new()&quot;, please see ExtUtils::ModuleMaker::Initializers.</p>
<p>The descriptions below are presented in hierarchical order rather than alphabetically. The order is that of ''how close to the surface can a particular method called?'', where 'surface' means being called within &quot;ExtUtils::ModuleMaker::complete_build()&quot;. So methods called within &quot;complete_build()&quot; are described before methods which are only called within other quasi-private methods. Some of the methods described are also called within ExtUtils::ModuleMaker::Interactive methods. And some quasi-private methods are called within both public and other quasi-private methods. Within each heading, methods are presented more or less as they are first called within the public or higher-order quasi-private methods.</p>
<p>Happy subclassing!</p> <h2>METHODS</h2> <h3>Methods Called within &quot;complete_build()&quot;</h3>
<p><i></i><i>&quot;create_base_directory&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;create_base_directory within complete_build()
  Purpose   : Create the directory where all the files will be created.
  Returns   : $DIR = directory name where the files will live
  Argument  : n/a
  Comment   : $self keys Base_Dir, COMPACT, NAME.  Calls method create_directory.
</pre>
<p><i></i><i>&quot;create_directory()&quot;</i><i></i></p>

<pre>  Usage     : create_directory( [ I&lt;list of directories to be built&gt; ] )
              in complete_build; create_base_directory; create_pm_basics
  Purpose   : Creates directory(ies) requested.
  Returns   : n/a
  Argument  : Reference to an array holding list of directories to be created.
  Comment   : Essentially a wrapper around File::Path::mkpath.  Will use
              values in $self keys VERBOSE and PERMISSIONS to provide
              2nd and 3rd arguments to mkpath if requested.
  Comment   : Adds to death message in event of failure.
</pre>
<p><i></i><i>&quot;print_file()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;print_file($filename, $filetext) within complete_build()
  Purpose   : Adds the file being created to MANIFEST, then prints text to new
              file.  Logs file creation under verbose.  Adds info for
              death_message in event of failure.
  Returns   : n/a
  Argument  : 2 arguments: filename and text to be printed
  Comment   :
</pre> <h3>Methods Called within &quot;complete_build()&quot; as an Argument to &quot;print_file()&quot;</h3>
<p><i></i><i>&quot;text_README()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_README() within complete_build()
  Purpose   : Build README
  Returns   : String holding text of README
  Argument  : n/a
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
</pre>
<p><i></i><i>&quot;text_Todo()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_Todo() within complete_build()
  Purpose   : Composes text for Todo file
  Returns   : String with text of Todo file
  Argument  : n/a
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
  Comment   : References $self key NAME
</pre>
<p><i></i><i>&quot;text_Changes()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_Changes($only_in_pod) within complete_build;
              block_pod()
  Purpose   : Composes text for Changes file
  Returns   : String holding text for Changes file
  Argument  : $only_in_pod:  True value to get only a HISTORY section for POD
                             False value to get whole Changes file
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
  Comment   : Accesses $self keys NAME, VERSION, timestamp, eumm_version
</pre>
<p><i></i><i>&quot;text_test()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_test within complete_build($testnum, $module)
  Purpose   : Composes text for a test for each pm file being requested in
              call to EU::MM
  Returns   : String holding complete text for a test file.
  Argument  : Two arguments: $testnum and $module
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
              Will make a test with or without a checking for method new.
</pre>
<p><i></i><i>&quot;text_Makefile()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_Makefile() within complete_build()
  Purpose   : Build Makefile
  Returns   : String holding text of Makefile
  Argument  : n/a
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
</pre>
<p><i></i><i>&quot;text_Buildfile()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_Buildfile() within complete_build()
  Purpose   : Composes text for a Buildfile for Module::Build
  Returns   : String holding text for Buildfile
  Argument  : n/a
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass,
              e.g., respond to improvements in Module::Build
  Comment   : References $self keys NAME and LICENSE
</pre>
<p><i></i><i>&quot;text_proxy_makefile()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_proxy_makefile() within complete_build()
  Purpose   : Composes text for proxy makefile
  Returns   : String holding text for proxy makefile
  Argument  : n/a
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
</pre>
<p><i></i><i>&quot;text_MANIFEST_SKIP()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_MANIFEST_SKIP() within complete_build()
  Purpose   : Composes text for MANIFEST.SKIP file
  Returns   : String with text of MANIFEST.SKIP file
  Argument  : n/a
  Throws    : n/a
  Comment   : References $self key NAME
  Comment   : Originally adapted from David Golden's ExtUtils::ModuleMaker::TT
  Comment   : Updated to reflect ExtUtils::Manifest 1.70
              (distributed with Perl 5.26) plus travis and appveyor
              configuration files
</pre>
<p><i></i><i>&quot;text_pod_coverage_test()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_pod_coverage_test() within complete_build()
  Purpose   : Composes text for t/pod-coverage.t
  Returns   : String with text of t/pod-coverage.t
  Argument  : n/a
  Throws    : n/a
  Comment   : Adapted from Andy Lester's Module::Starter
  Comment   : I don't think of much of this metric, but Andy and Damian do,
              so if you want it you set INCLUDE_POD_COVERAGE_TEST =&gt; 1
</pre>
<p><i></i><i>&quot;text_pod_test()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_pod_test() within complete_build()
  Purpose   : Composes text for t/pod.t
  Returns   : String with text of t/pod.t
  Argument  : n/a
  Throws    : n/a
  Comment   : Adapted from Andy Lester's Module::Starter
  Comment   : I don't think of much of this metric, but Andy and Damian do,
              so if you want it you set INCLUDE_POD_TEST =&gt; 1
</pre>
<p><i></i><i>&quot;text_pm_file()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;text_pm_file($module) within complete_build()
  Purpose   : Composes a string holding all elements for a pm file
  Returns   : String holding text for a pm file
  Argument  : $module: pointer to the module being built
              (as there can be more than one module built by EU::MM);
              for the primary module it is a pointer to $self
</pre> <h3>Methods Called within &quot;text_pm_file()&quot;</h3>
<p><i></i><i>&quot;block_begin()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;block_begin($module) within text_pm_file()
  Purpose   : Composes the standard code for top of a Perl pm file
  Returns   : String holding code for top of pm file
  Argument  : $module: pointer to the module being built
              (as there can be more than one module built by EU::MM);
              for the primary module it is a pointer to $self
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass,
              e.g., you don't need Exporter-related code if you're building
              an OO-module.
  Comment   : References $self keys NAME and (indirectly) VERSION
</pre>
<p><i></i><i>&quot;process_attribute()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;process_attribute($module, @keys)
              within block_begin(), text_test(),
              text_pm_file(),  block_pod(), complete_build()
  Purpose   :
              For the particular .pm file now being processed (value of the
              NAME key of the first argument: $module), see if there exists a
              key whose name is the second argument.  If so, return it.
              Otherwise, return the value of the key by that name in the
              EU::MM object.  If we have a two-level hash (currently only in
              License_Parts, process down to that level.
  Arguments : First argument is a reference to an anonymous hash which has at
              least one element with key NAME and value of the module being
              processed.  Second is an array of key names, although in all but
              one case it's a single-element (NAME) array.
  Comment   : [The method's name is very opaque and not self-documenting.
              Function of the code is not easily evident.  Rename?  Refactor?]
</pre>
<p><i></i><i>&quot;block_subroutine_header()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;block_subroutine_header($module) within text_pm_file()
  Purpose   : Composes an inline comment for pm file (much like this inline
              comment) which documents purpose of a subroutine
  Returns   : String containing text for inline comment
  Argument  : $module: pointer to the module being built
              (as there can be more than one module built by EU::MM);
              for the primary module it is a pointer to $self
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
              E.g., some may prefer this info to appear in POD rather than
              inline comments.
</pre>
<p><i></i><i>&quot;block_new_method()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;block_new_method() within text_pm_file()
  Purpose   : Build 'new()' method as part of a pm file
  Returns   : String holding sub new.
  Argument  : $module: pointer to the module being built
              (as there can be more than one module built by EU::MM);
              for the primary module it is a pointer to $self
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass,
              e.g., pass a single hash-ref to new() instead of a list of
              parameters.
</pre>
<p><i></i><i>&quot;block_include_file_in_pm()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;block_include_file_in_pm() within text_pm_file()
  Purpose   : Include text from an arbitrary file on disk in .pm file,
              e.g., subroutine stubs you want in each of several extra
              modules.
  Returns   : String holding text of arbitrary file.
  Argument  : $module: pointer to the module being built
              (as there can be more than one module built by EU::MM);
              for the primary module it is a pointer to $self
  Throws    : n/a
  Comment   : References $self-&gt;{INCLUDE_FILE_IN_PM}, whose value must be a
              path to a single, readable file
</pre>
<p><i></i><i>&quot;block_pod()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;block_pod($module) inside text_pm_file()
  Purpose   : Compose the main POD section within a pm file
  Returns   : String holding main POD section
  Argument  : $module: pointer to the module being built
              (as there can be more than one module built by EU::MM);
              for the primary module it is a pointer to $self
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass
  Comment   : In StandardText formulation, contains the following components:
              warning about stub documentation needing editing
              pod wrapper top
              NAME - ABSTRACT
              SYNOPSIS
              DESCRIPTION
              USAGE
              BUGS
              SUPPORT
              HISTORY (as requested)
              AUTHOR
              COPYRIGHT
              SEE ALSO
              pod wrapper bottom
</pre>
<p><i></i><i>&quot;block_final()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;block_final() within text_pm_file()
  Purpose   : Compose code and comment that conclude a pm file and guarantee
              that the module returns a true value
  Returns   : String containing code and comment concluding a pm file
  Argument  : $module: pointer to the module being built
              (as there can be more than one module built by EU::MM);
              for the primary module it is a pointer to $self
  Throws    : n/a
  Comment   : This method is a likely candidate for alteration in a subclass,
              e.g., some may not want the comment line included.
</pre> <h3>All Other Methods</h3>
<p><i></i><i>&quot;death_message()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;death_message( [ I&lt;list of error messages&gt; ] )
              in validate_values; create_directory; print_file
  Purpose   : Croaks with error message composed from elements in the list
              passed by reference as argument
  Returns   : [ To come. ]
  Argument  : Reference to an array holding list of error messages accumulated
  Comment   : Different functioning in modulemaker interactive mode
</pre>
<p><i></i><i>&quot;log_message()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;log_message( $message ) in print_file;
  Purpose   : Prints log_message (currently, to STDOUT) if $self-&gt;{VERBOSE}
  Returns   : n/a
  Argument  : Scalar holding message to be logged
  Comment   :
</pre>
<p><i></i><i>&quot;pod_section()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;pod_section($heading, $content) within
              block_pod()
  Purpose   : When writing POD sections, you have to 'escape'
              the POD markers to prevent the compiler from treating
              them as real POD.  This method 'unescapes' them and puts header
              and closer around individual POD headings within pm file.
  Arguments : Variables holding POD section name and text of POD section.
</pre>
<p><i></i><i>&quot;pod_wrapper()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;pod_wrapper($string) within block_pod()
  Purpose   : When writing POD sections, you have to 'escape'
              the POD markers to prevent the compiler from treating
              them as real POD.  This method 'unescapes' them and puts header
              and closer around main POD block in pm file, along with warning
              about stub documentation.
  Argument  : String holding text of POD which has been built up
              within block_pod().
  Comment   : $head and $tail inside pod_wrapper() are optional and, in a
              subclass, could be redefined as empty strings;
              but $cutline is mandatory as it supplies the last =cut
</pre> <h2>SEE ALSO</h2>
<p><i>ExtUtils::ModuleMaker</i>, <i>ExtUtils::ModuleMaker::Initializers</i>.</p>
