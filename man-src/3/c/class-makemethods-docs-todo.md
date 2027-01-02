---
title: "Class::MakeMethods::Docs::ToDo(3)"
name: "class-makemethods-docs-todo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-docs-todo/"
description: "Class::MakeMethods::Docs::ToDo – Ideas, problems, and suggestions"
---

<p>Class::MakeMethods::Docs::ToDo – Ideas, problems, and suggestions</p> <h2>SYNOPSIS</h2>
<pre><code>There are lots of things that could be done to improve this module.</code></pre><h2>DISTRIBUTION ISSUES</h2>
<p>Issues about the distribution and supporting files, rather than the code:</p> <h3>Documentation</h3>
<ul> <li>Make sure that the documentation is broken up into appropriately-sized chunks, and that people will know which section to look at.</li> <li>As user questions arrive, add the answers as documentation points or examples.</li> <li>Assemble annotated examples and tutorials, and either link to or distribute them.</li> <li>Finish overhauling Template documentation.</li> <li>Include Global and InsideOut uses in the EXAMPLES section</li> <li>Template Internals: Finish documenting disk-based meta-method code-caching.</li>
</ul> <h3>Tests</h3>
<ul> <li>Use Devel::Coverage to measure test coverage, and fill in missing cases.</li> <li>Finish tests for Standard and Composite modules.</li>
</ul> <h2>GENERAL ISSUES</h2>
<ul> <li>It does not appear to be possible to assign subroutine names to closures within Perl. As a result, debugging output from Carp and similar sources will show all generated methods as &quot;<b>ANON()</b>&quot; rather than &quot;<b>YourClass::methodname()</b>&quot;. <p>UPDATE: There now seem to be fixes for this which should be integrated: See the new Sub::Name module and http://perlmonks.org/index.pl?node_id=304883</p> </li> <li>For scalar methods (and others) it would be nice to have a simple bounds-checking interface to approve or reject (with an exception) new values that were passed in. <p>As pointed out by Terrence Brannon, the right interface to adopt is probably that of Attribute::Types:</p>  <pre>  use Class::MakeMethods::Standard::Hash (
    'scalar' =&gt; [ 'count' =&gt; { TYPE =&gt; 'INTEGER' } ],
    'scalar' =&gt; [ 'name' =&gt; { TYPE =&gt; qr/^[A-Z]\w*$/ } ],
    'scalar' =&gt; [ 'account' =&gt; { TYPE =&gt; &amp;checksum_account_number } ]
  );
    </pre> </li> <li>Improve use of _diagnostic hooks for debugging. Add various &quot;(Q)&quot; debug diagnostics.</li> <li>Finish building Inheritable array and object accessors.</li> <li>Finish building Composite::* packages.</li> <li>Resolve DESTROY-time issues with Standard::Inheritable, Composite::Inheritable, and Template::InsideOut.</li> <li>Add slice and splice functionality to Standard::*:hash and Composite::*:hash.</li>
</ul> <h2>TEMPLATE CLASSES</h2> <h3>Template::Generic</h3>
<ul> <li>Allow untyped object accesors if &quot;class&quot; attribute is not set. (Suggested in Jan-01 NY Perl Seminar discussion.)</li> <li>Standardize naming templates for array, hash, other method types. <p>Deprecate verb_x methods? Or at last make them consistently available both ways.</p> <p>Make list methods consistent with hash_of_lists methods, in action, and in name (x_verb). Also for others (e.g., set_ clear_ boolean)</p> </li> <li>Should default object template provide auto-create behavior on -&gt;<b>get()</b>?</li> <li>Generalize the &quot;Generic:scalar -init_and_get&quot; interface to support memoizing values for other accessor types.</li> <li>Consider adding hash each and array iterator methods, using a closure to provide iteration.</li> <li>Add support for tied arrays &amp; scalars, a la tiedhash</li> <li>Add string_multiple_index.</li> <li>Extend index methods to support weak indexes with WeakRef. Perhaps just have it accept a hash ref to use as the index, and then allow people to pass in tied hashes?</li> <li>Maybe make private or protected method croak if they were called by a method_init method which was called by an outside package. <p>Not entirely clear what the right semantics or security precautions are here...</p> </li>
</ul> <h3>Template::Generic Subclasses</h3>
<ul> <li>Finish building code_or_scalar meta-method.</li> <li>Finish building Class::MakeMethods::ClassInherit subclass. <p>Need to work out how to capture changes for non-scalar values. For example, if a subclass inherits an array accessor and then pops it, is there some way to provide them with copy-on-write?</p> </li> <li>Add enumerated string/number type. <p>Provide helper methods with map of associated values (ex $o-&gt;port = 80 ... $o-&gt;port_readable eq 'HTTP' ). Cf. code for earlier unpublished 'lookup' method type.</p> </li> <li>For StructBuiltin: <p>Add -fatal flag to die if core func returns false / undef Add call method to recall method with alternative arguments. Add -nocall flag to not call core func on new.</p> </li> <li>Replace ClassName:static_hash_classname with Class:indexed_string.</li>
</ul> <h3>Template Internals</h3>
<ul> <li>Figure out which modules, if any, should actually be using AutoLoader. Probably just Template::Generic?</li> <li>Give users a way to do meta-method code-caching in Perl library hierarchy, rather than in /tmp/auto or other user-specified directory.. <p>Provide mechanism for pre-generating these at install time.</p> <p>Perhaps load these via do, rather than open/read/eval?</p> <p>Perhaps pre-generate expanded libs with all of the -imports resolved?</p> </li> <li>Support generating code files and loading them as needed. <p>This would be similar to Class::Classgen, except that we'd do the generation at run-time the first time it was required, rather than in a separate pass.</p> <p>For example, given the following declaration:</p>  <pre>  package Foo::Bar;
  Class::MakeMethods::Template::Hash-&gt;import(-codecache=&gt;'auto', scalar=&gt;'foo');
    </pre> <p>We should be able to write out the following file:</p>  <pre>  cat 'auto/Foo/Bar/methods-line-2.pl'
  # NOTE: Generated for Foo::Bar by the Class::MakeMethods module.
  # Changes made here will be lost when Foo::Bar is modified.
  package Foo::Bar;
  sub foo {
    my $self = shift;
    if ( scalar @_ ) {
      $self-&gt;{'foo'} = shift();
    }
    $self-&gt;{'foo'}
  }
    </pre> <p>Then on subsequent uses, we can just re-load the generated code:</p>  <pre>  require &quot;auto/Foo/Bar/methods-line-2.pl&quot;;
    </pre> <p>To do this, we need to:</p> </li>
</ul> <ul> <li>Provide an option to select this if desired; maybe ... import('-cache' =&gt; 'auto/', ...)?</li> <li>Figure out which directory we can/should write into.</li> <li>Re-evaluate the textual code templates, without generating the closures. Substitute in any _STATIC_ATTR_ values. Make other _ATTR_ values point to some public lookup table or package scalar.</li> <li>Notice if the source file (or Class::MakeMethods modules) has been updated more recently than the generated file.</li>
</ul>  <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
