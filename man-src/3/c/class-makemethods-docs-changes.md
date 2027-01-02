---
title: "Class::MakeMethods::Docs::Changes(3)"
name: "class-makemethods-docs-changes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-docs-changes/"
description: "Class::MakeMethods::Docs::Changes – History of Class::MakeMethods"
---

<p>Class::MakeMethods::Docs::Changes – History of Class::MakeMethods</p> <h2>SYNOPSIS</h2>
<pre><code>Revision history for Class::MakeMethods.</code></pre><h2>CHANGES</h2> <h3>Version 1.010</h3>
<dl> 
<dt>2004/09/06</dt> 
<dd>Moved <b>get_declarations()</b> and associated documentation from Standard module to superclass.</dd> 
<dt>2004/09/03</dt> 
<dd>Developed test.pl test harness with recursive file search to fix Windows &quot;command line too long&quot; errors.</dd> 
<dt>2004/09/01</dt> 
<dd>Moved Template::TextBuilder and Template::DiskCache into Utility:: namespace. <p>Added support for defaults with -- and -param to Standard <b>get_declarations()</b>.</p> </dd> 
<dt>2004/08/12</dt> 
<dd>Began testing and integrating tied-value patches from Dominique Dumont.</dd> 
<dt>2004/04/27</dt> 
<dd>Added method types to Evaled::Hash.</dd> 
<dt>2004/04/23</dt> 
<dd>Added skeleton of a new Evaled::Hash class.</dd>
</dl> <h3>Version 1.009</h3>
<dl> 
<dt>2003/09/25</dt> 
<dd>Added Emulator::mcoder and compatibility tests. <p>Released to CPAN as Class-MakeMethods-1.009.tar.gz.</p> </dd> 
<dt>2003/09/22</dt> 
<dd>Added support for lvalue methods to Template and Template::Generic. Added a few tests to demonstrate they're working. Added an example to Docs::Examples. <p>Added Emulator::accessors and compatibility tests.</p> <p>Minor documentation improvements.</p> </dd>
</dl> <h3>Version 1.008</h3>
<dl> 
<dt>2003/09/05</dt> 
<dd>Adjusted layout of test directories in another attempt to solve a MakeMaker/shell-glob issue on Windows that was preventing make test from running correctly. <p>Removed Template::PseudoHash, since this package never really worked, as pointed out by a question from Mike Castle. Management of array-based objects can be handled by any of the existing ::Array subclasses, and support for pseudo-hashes would not provide any useful new capabilities.</p> <p>Added support for &quot;Template::Universal:forward_methods -delegate&quot; and &quot;Template::Generic:object --soft_delegate&quot; based on a suggestion from Peter Chen. Extended behavior of Template -subs handling to make it easy to add such functionality in the future.</p> <p>Released to CPAN as Class-MakeMethods-1.008.tar.gz.</p> </dd> 
<dt>2003/09/02</dt> 
<dd>Adjusted DESTROY behavior of Template::InsideOut and cleaned up documentation.</dd>
</dl> <h3>Version 1.007</h3>
<dl> 
<dt>2003/09/01</dt> 
<dd>Made Template definitions automatically import their class's generic definitions, if present. This eliminates the need for Generic subclasses to explicitly redeclare every method it inherits, and should obviate the &quot;missing declaration&quot; problems referenced below. <p>Updated the names of several Template subclasses, with stubs at the old names for backwards compatibility: Flyweight becomes InsideOut, Static becomes Global, and Struct becomes Array.</p> <p>Added Template::Inheritable and basic tests for it.</p> <p>Eliminated use of legacy Test.pm from remaining tests, except for MethodMaker emulation.</p> <p>Rearranged test directories in an effort to avoid a reported bug with the test path of t/*/*.t under Windows.</p> <p>Released to CPAN as Class-MakeMethods-1.007.tar.gz.</p> </dd> 
<dt>2003/08/27</dt> 
<dd>Added section to Class::MakeMethods/EXTENDING documentation based on question from Terrence Brannon.</dd> 
<dt>2003/02/07</dt> 
<dd>Fixed missing declaration of Template::Hash:instance, reported via RT.</dd>
</dl> <h3>Version 1.006</h3>
<dl> 
<dt>2003/01/26</dt> 
<dd>Additional documentation touch-ups. Moved miscellaneous POD files into the Docs directory. <p>Added new test scripts from Class-MethodMaker-1.08, although we don't yet pass them. In particular, I need to add support for the new method types added in 1.04: tie_scalar, tie_list, object_tie_list, object_tie_hash</p> <p>Also need to compare against the changes included in Class-MethodMaker-1.09 and 1.10, which don't seem to include any new test code, but do include functionality changes.</p> </dd> 
<dt>2002/12/12</dt> 
<dd>Re-integrated Template and Emulator packages; the separate distribution turned out to be a hastle rather than a convenience. However, in order to keep test scripts for each subsystem separate, I'm now using a Makefile.PL attribute to specify a two-level deep directory tree of test scripts; I hope this doesn't break on Windows... <p>Fixed possible &quot;use of undefined as a reference&quot; problem in Standard::*::array method generators, reported by Jared Rhine.</p> <p>Tried to improve documentation, based on feedback from Jared Rhine. Expunged ReadMe.pod. Extracted method catalogs into Catalog.pod. Moved examples to new Example.pod, although that underlines how few examples there are.</p> </dd>
</dl> <h3>Version 1.005</h3>
<dl> 
<dt>2002/06/06</dt> 
<dd>Added Autoload interface. <p>Modified Attribute interface to add &quot;inheritable&quot; default logic for Maker class parameter. (Suggested by Malcolm Cook.)</p> <p>Fixed typo in documentation for Standard::Universal. (Spotted by Malcolm Cook.)</p> </dd>
</dl> <h3>Version 1.004</h3>
<dl> 
<dt>2002/03/23</dt> 
<dd>Released to CPAN as Class-MakeMethods-1.004.tar.gz.</dd> 
<dt>2002/03/16</dt> 
<dd>Allow double-colons between package name and method generator name.</dd> 
<dt>2002/02/19</dt> 
<dd>Fixed related use of undef in Standard::*:hash methods.</dd> 
<dt>2002/02/14</dt> 
<dd>Adjusted Standard::*:hash methods to avoid assuming that the hashref already exists.</dd> 
<dt>2002/02/07</dt> 
<dd>Added missing *_reset =&gt; clear to Template number --counter interface.</dd> 
<dt>2002/02/02</dt> 
<dd>Adjusted error message in Utility::ArraySplicer</dd> 
<dt>2002/01/26</dt> 
<dd>Applied small documentation corrections suggested by Adam Spiers. <p>Added Standard::Universal:alias.</p> </dd>
</dl> <h3>Version 1.003</h3>
<dl> 
<dt>2002/01/24</dt> 
<dd>Folded &quot;Getting Started Guide&quot; POD into main module documentation. <p>Renamed Utility::TakeName to Emulator.</p> <p>Split Template and Emulator packages into their own distributions.</p> <p><b>Please Note:</b> This means that to fully upgrade you must retrieve all three of these files:</p>  <pre>  Class-MakeMethods-1.003.tar.gz 
  Class-MakeMethods-Template-1.003.tar.gz 
  Class-MakeMethods-Emulator-1.003.tar.gz
    </pre> <p>Of course, if you're not using the Template or Emulator classes, there's no need to download them...</p> </dd> 
<dt>2002/01/21</dt> 
<dd>Started bumping sub-version numbers and not using sub-sub-versions, to shorten distribution names and more closely match standard practice. <p>Added Composite::Inheritable:hook and matching test. Added Composite-&gt;CurrentResults method to easily access, update composite method results.</p> </dd>
</dl> <h3>Version 1.000.*</h3>
<dl> 
<dt>v1.000.16 - 2002/01/21</dt> 
<dd>Released to CPAN as v1.000.016.</dd> 
<dt>v1.000.16 - 2002/01/20</dt> 
<dd>Adjusted the hash and array methods in the Standard::* and Composite::* packages to properly accept a set-contents call with a single reference argument, and to return contents rather than ref in list context.</dd> 
<dt>v1.000.16 - 2002/01/14</dt> 
<dd>Fixed a subtle bug in a test script inherited from Class::MethodMaker: 4_Template_hash_hash_array.t and 7_MethodMaker_hash_of_lists.t both relied on &quot;keys %hash&quot; returning the keys in a particular order, which *almost* always worked, but caused failures on one or more Perl version/platform combinations.</dd> 
<dt>v1.000.15 - 2002/01/14</dt> 
<dd>Released to CPAN as v1.000.015.</dd> 
<dt>v1.000.15 - 2002/01/12</dt> 
<dd>Renamed Basic::Static to Basic::Global for consistency with Standard and Composite. Hopefully, there aren't many users of this module yet; please accept my apologies if this breaks your code. <p>Eliminated &quot;local @_ = ...&quot;, which appears to cause a scoping problem on Perl 5.6. Thanks to Adam Spiers for a thorough bug report. (See http://www.perlmonks.org/index.pl?node_id=138370 for details.)</p> <p>Extended Template::Generic to support &quot;array --get_set_ref&quot; method style requested by Adam Spiers.</p> <p>Various documentation tweaks, including feedback from Adam Spiers: Adjusted documentation to downplay Basic::* modules as a starting point, in favor of Standard::* ones. Trimmed out some duplicated documentation in favor of more &quot;See L&lt;...&gt;&quot; links. Adjusted documentation of *::Inheritable packages in an attempt to clarify the way in which the inheritance tree is searched for a value.</p> <p>Factored out common code from Standard::Inheritable and Composite::Inheritable to new module, Utility::Inheritable. Factored out common code from Standard::Hash and Standard::Array to new module, Utility::ArraySplicer. Factored out common code from Template::Universal to new module, Utility::Ref. Renamed Emulator::TakeName to Utility::TakeName (this is internal use only, so there should be no public impact).</p> </dd> 
<dt>v1.000.15 - 2001/12/01</dt> 
<dd>Adjusted Template::Universal's code for _CALL_METHODS_FROM_HASH_, to ensure that method/arg pairs are called in order they were passed in.</dd> 
<dt>v1.000.15 - 2001/07/04, 2001/07/19</dt> 
<dd>Minor additions to documentation of various method types.</dd> 
<dt>v1.000.14 - 2001/07/01</dt> 
<dd>Released as v1.000.014.</dd> 
<dt>v1.000.14 - 2001/06/25, 2001/06/29, 2001/07/01</dt> 
<dd>Removed Makefile rule from Makefile.PL to avoid warnings when used with recent versions of ExtUtils::MakeMaker, which also define a similar rule. (Based on bug report from Ron Savage.) <p>Fixed test failure for machines with P5.6 but no Attribute::Handlers. (Reported by Ron Savage, Jay Lawrence.)</p> <p>Added Template::Flyweight:string_index. (But still needs test script.)</p> <p>Added Standard::Universal. (But still needs test scripts.)</p> <p>Minor touch-ups to ReadMe and Guide documentation.</p> </dd> 
<dt>v1.000.13 - 2001/05/16, 2001/05/18, 2001/05/20, 2001/06/02, 2001/06/22, 2001/06/24</dt> 
<dd>To date, this module has been circulated under several provisional names: it was originally floated as a possible version-2 rewrite of Class::MethodMaker, then renamed to Class::Methods when it forked from that project, and then briefly to Class::MethodGenerator. (Note that it can be surprisingly difficult to comply with both of these perlmodlib guidelines: &quot;To be portable each component of a module name should be limited to 11 characters. [...] Always try to use two or more whole words.&quot;) In the end, I selected Class::MakeMethods, as it is two whole words, and is reminiscent of Class::MethodMaker without being confusing (I hope!), and I believe this issue is now settled. <p>Standardized syntax for global options; renamed -implementation to -MakerClass and -target_class to -TargetClass. Moved $TargetClass and other context information into %CONTEXT with _context accessor. Added ForceInstall.</p> <p>Completed re-simplification of build directories; we're back to a single Makefile, which avoids a warning in P5.6.0.</p> <p>Added Attribute interface for use with P5.6 and later, based on Attribute::Handlers.</p> <p>Renamed &quot;Simple&quot; subclasses to &quot;Basic&quot;. Added documentation and initial tests.</p> <p>Added Standard subclasses with parameter parsing and more powerful accessors.</p> <p>Modified Emulator::Struct to use Standard::* methods. Found struct test from P5.7, and added auto_init functionality to match.</p> <p>Added Composite::* subclasses.</p> <p>Added Emulator::AccessorFast.</p> <p>Added Class::MakeMethods::Guide with introduction and examples.</p> <p>Continued clean-up effort on Template documentation. Renamed Template &quot;attributes&quot; to &quot;method parameters&quot; to avoid confusion with Perl attributes. Retitled Template naming rules from &quot;templates&quot; to &quot;interfaces&quot;.</p> <p>Changed initialization code expressions of Template::Class in hopes of P5.6.1 compatibility. (Problem reported by M Schwern.)</p> <p>Added 'Template::Generic:new --and_then_init' based on feedback from Jay Lawrence.</p> </dd>
</dl> <h3>Early 1.000 versions</h3>
<dl> 
<dt>v1.000.12 - 2001/05/14</dt> 
<dd>Renamed module to Class::MethodGenerator, although naming questions remain. <p>Moved Template subclasses into Template::* namespace. Simplified build directory and makefile structure.</p> <p>Changed initialization code expressions of Template::PackageVar, ClassVar for P5.6.0 compatibility. (Reported by M Schwern.)</p> </dd> 
<dt>v1.000.11 - 2001/05/07, 2001/05/12</dt> 
<dd>Eliminated Bundle file. Moved general documentation to cm_base. <p>Renamed Class::Methods::Base to Class::Methods::Generator.</p> <p>Extracted code for Template declarations to new Class::Methods::Template module. Extracted disk-caching to new Template::DiskCache module. Moved TextBuilder into the Template:: tree.</p> <p>Moved _namespace_capture code to new package Class::Methods::Emulator::TakeName.</p> <p>Added Simple::Hash subclass.</p> </dd> 
<dt>v1.000.10 - 2001/04/26, 2001/05/02, 2001/05/04</dt> 
<dd>Moved _namespace_capture and _namespace_release to Class::Methods::Base. <p>Additional doc tweakage. Moved ReadMe documentation to Bundle::ClassMethods. Merged Extending documentation into Base.</p> <p>Removed spurious uses of -default =&gt; 'default' in templates.</p> <p>Added new ClassInherit subclass and Emulator::Inheritable.</p> <p>Expunged Index subclass in favor of boolean_index and string_index types on Generic.</p> <p>Moved Struct:builtin_isa type to new package, StructBuiltin.</p> <p>Refactored code templating function as Class::Methods::Base::TextBuilder.</p> </dd> 
<dt>v1.000.9 - 2001/03/24</dt> 
<dd>Reversed sense of - and --, as it was in 1.000.1. <p>Separated source files into separate directories with distinct Makefiles and test hierarchies. This should clarify the boundaries between the core method-generation code, the common constructor/accessor methods, and the various emulator and experimental packages.</p> </dd> 
<dt>v1.000.8 - 2001/01/19</dt> 
<dd>Following receipt of a suggestion to fork from the maintainer of Class::MethodMaker, renamed package from Class::MethodMaker v2.0 to Class::Methods v1.000. <p>Adjusted documentation to reflect fork, although additional cleanup is still needed.</p> <p>Moved backward compatibility to Emulator::MethodMaker subclass.</p> <p>Added Generic -compatibility array index_* and hash_of_arrays *_last and *_set methods to match changes in Class::MethodMaker v1.02. Added Emulator::MethodMaker support for the '-static' flag. The emulator now completely satisfies the enclosed test suites, from Class::MethodMaker v0.92 and v1.02.</p> </dd> 
<dt>v1.000.7 - 2001/01/05, 2001/01/06, 2001/01/07</dt> 
<dd>Moved core code and internal code to Internals.pm. MethodMaker.pm now contains only some require statements and the general user guide documentation. <p>Moved ReadMe.pod, Changes.pod, and ToDo.pod into MethodMaker directory. Separated Catalog.pod, Extending.pod, RelatedModules.pod.</p> <p>Included version 1 docs as Class::Methods::OriginalDocs; minor revisions for clarity.</p> <p>Renamed Package subclass to PackageVar, Class to ClassVar.</p> <p>Added Emulation::Struct subclass.</p> <p>Added support for shifting targets with make( -target_class =&gt; Package, ... ).</p> <p>Extended ClassName subclass to handle requiring, rather than creating subclases.</p> </dd> 
<dt>v1.000.6 - 2000/12/29, 2001/01/02, 2001/01/04</dt> 
<dd>Restored -sugar import option for compatibility with earlier versions. <p>Added plural names to &quot;Generic:hash -compatibility&quot; to support v0.92 usage.</p> <p>Replaced use of substr(..., 0, 1) with ... =~ s/^-// for P5.004 compatibility; problem found by Scott Godin.</p> <p>Copy @_ before splicing and pushing on to it for P5.004 compatibility.</p> <p>Expunged duplicate lines from Generic.pm's array_of_objects; found by Ron Savage.</p> <p>Renamed Hash.pm's delete and exists behaviors to avoid possible run-time import conflict with Generic.pm's behaviors; failure reported by Ron Savage.</p> <p>Added _STATIC_ATTR_{return_value_undefined} attributes to Generic string and number to allow overrides of this functionality.</p> <p>Minor doc touchups and expanded examples section.</p> </dd> 
<dt>v1.000.5 - 2000/11/28, 2000/12/16, 2000/12/28</dt> 
<dd>Added Universal -warn_calls modifier. <p>Folded various pod files together into main module's inline documentation. Updated catalog of existing implementations in documentation. Added pointers to some tutorials and books which discuss Class::Methods.</p> <p>Standardized naming of test scripts.</p> <p>Can now specify default template name, via -default=&gt;&quot;foo&quot;.</p> </dd> 
<dt>v1.000.4 - 2000/11/22</dt> 
<dd>Separated string, number, and boolean from the Generic scalar methods. <p>Provide _disk_cache to shortcut the lengthy _interpret_text_builder process.</p> <p>Fixes to ClassName implementation.</p> <p>Change to forward methods to provide better error messages when object is empty.</p> </dd> 
<dt>v1.000.3 - 2000/11/03</dt> 
<dd>Rearranged documentation into separate files in the pod/ directory. <p>Collapsed find_target_class and make functionality into import; moved support for the old functions to the Compatibility module.</p> <p>Adjusted tests to generally use standard syntax, and not Compatibility hooks.</p> </dd> 
<dt>v1.000.2.1 - 2000/10/23</dt> 
<dd>Moved commonly-accessible information to Universal. <p>Added block{...} replacement for enhanced behavior templating.</p> <p>Added modifier mechanism to support -private and -protected.</p> <p>May need to be able to specify import ordering so that modifiers are applied in the right order. This hasn't bit me yet, but it's there. Darn.</p> </dd> 
<dt>v1.000.2 - 2000/10/22</dt> 
<dd>Completed generalization of Generic methods from Static and Hash. Rewrote ClassVar and PackageVar to use Generic framework. <p>Attribute expansion can now substitute values besides name, using *{attr}.</p> <p>Added _diagnostics function and documentation of all failure messages.</p> <p>Added SEE ALSO section to documentation, brief review of Class::* on CPAN. Stumbled across Damian Conway's very nice Class::Contract module.</p> <p>Added Scalar and Flyweight implementations.</p> </dd> 
<dt>v1.000.1.1 - 2000/10/21</dt> 
<dd>Rolled back change from yesterday; can still pick templates like '-java'. Allow attributes to be specified as '--foo'=&gt;'bar' or '--'=&gt;{foo=&gt;'bar'} <p>Automated caching for meta-method definition hashes.</p> <p>Generalized several Static and Hash interfaces into Generic templates. Added Static:array and Static:code support.</p> <p>Allow global -import to set default sources for templates, exprs, behaviors.</p> </dd> 
<dt>v1.000.1 - 2000/10/19</dt> 
<dd>Support inheritance of templates between meta-methods with -import. <p>Made &quot;template&quot; an attribute, rather than a special state variable.</p> <p>Allow any attribute to be specified as -foo=&gt;'bar'. Changed selection of standard templates from '-java' to '--java'.</p> <p>Initial support for string-eval behaviors and code_exprs, and Generic.pm</p> </dd> 
<dt>v1.000.0 - 2000/10/14, 2000/10/15</dt> 
<dd>Completed initial pass of full rewrite. <p>Assorted cleanup of syntax and documentation.</p> <p>Moved Hash, Static, and Index implementations into separate packages.</p> </dd> 
<dt>v0.9.3 - 2000/09/30</dt> 
<dd>Refactored subclass_name and class_registry. <p>Folded in some misc improvements from Class::MethodMaker 1.0.</p> </dd> 
<dt>v0.97x - 2000/08/04 to 2000/08/13</dt> 
<dd>Forked from Class::MethodMaker 0.96. Substantial rewrite started <p>Created build_meta_method and refactored many methods to use it.</p> <p>Added new_hash, hash_init, new_from_prototype.</p> <p>Extended arg format. Added -template=&gt;behavior_name. Added support for array-of-names arguments.</p> <p>Performance tuning. Additional refactoring to support AutoSplit functionality.</p> <p>Also folded in some older changes and additions from Evolution's internal collection of MethodMaker subclasses:</p> </dd>
</dl> <h3>Class::MethodMaker::Extensions</h3>
<p>Change notes from unreleased collection of extensions to Class::MethodMaker that were later folded into Class::MakeMethods:</p>

<pre>  2000/01/12 Added set_foo, clear_foo to class_var hashes.
  1999/07/27 Added subclass_name.
  1999/04/15 Changed class_var to use symbol table lookups, not eval &quot;&quot;.
  1999/04/05 Changed determine_once to check again if undefined.
  1999/03/25 Added singleton method.
  1998/09/18 Finished integration of class_registry handlers.
  1998/07/31 Added class_var and classnames handlers.
  1998/06/12 Added lookup handlers.
  1998/05/09 Created no_op and determine_once method groups.
</pre>
