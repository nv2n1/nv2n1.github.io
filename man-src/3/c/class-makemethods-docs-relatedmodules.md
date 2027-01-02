---
title: "Class::MakeMethods::Docs::RelatedModules(3)"
name: "class-makemethods-docs-relatedmodules"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-docs-relatedmodules/"
description: "Class::MakeMethods::Docs::RelatedModules – Survey of Class Builders"
---

<p>Class::MakeMethods::Docs::RelatedModules – Survey of Class Builders</p> <h2>SYNOPSIS</h2>
<pre><code>  http://search.cpan.org/search?mode=module&amp;query=Class</code></pre><h2>DESCRIPTION</h2>
<p>There are a variety of modules on CPAN dedicated to the purpose of generating common constructor and accessor methods. Below, I survey several of these, summarizing some basic features and technical approaches, and comparing them to Class::MakeMethods and other modules.</p> <h3>Caution</h3>
<p><b>Please note that these comments are for basic comparison purposes</b> <b>only and may be incorrect or out of date.</b> Please consult the documentation from a current version of each module for more specific details. Corrections and clarifications would by welcomed by the author at the email address below.</p> <h3>Points of Comparison</h3>
<p>In general, I compared the following characteristics:</p>
<dl> 
<dt>Distribution</dt> 
<dd>Is it included with Perl, or on CPAN? Is it being actively maintained?</dd> 
<dt>Usage</dt> 
<dd>How do you go about declaring your class's methods?</dd> 
<dt>Mechanism</dt> 
<dd>How are they generated and delivered?</dd> 
<dt>Instance type</dt> 
<dd>Are the objects of your class blessed hashes, or something else?</dd> 
<dt>Core Methods</dt> 
<dd>Does the module provide a constructor and basic accessors? Are there specialized methods for hash-ref, array-ref, and object-ref accessors?</dd> 
<dt>Extensible</dt> 
<dd>Can you subclass the package to create new types of methods, or is there some other way to extend it?</dd> 
<dt>Other Methods</dt> 
<dd>Other types of methods provided.</dd> 
<dt>Emulator</dt> 
<dd>Does Class::MakeMethods provide a drop-in replacement for this module?</dd> 
<dt>Comments</dt> 
<dd>Other characteristics or features of note.</dd>
</dl> <h2>RELATED MODULES</h2> <h3>accessors</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Uploaded Sep 2003.</dd> 
<dt>Comments</dt> 
<dd>I have not yet reviewed this module in detail.</dd> 
<dt>Example</dt> 
<dd> <pre>  package MyObject;
  use accessors qw( foo bar baz );
    </pre> </dd>
</dl> <h3>Attribute::Property</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN.</dd> 
<dt>Comments</dt> 
<dd>I have not yet reviewed this module in detail.</dd>
</dl> <h3>Class::Accessor</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 4/01.</dd> 
<dt>Usage</dt> 
<dd>Inherit and call function with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Cleanly.</dd> 
<dt>Standard Methods</dt> 
<dd>Scalar accessors.</dd> 
<dt>Extensible</dt> 
<dd>Yes.</dd> 
<dt>Comments</dt> 
<dd>Accessor methods call overwritable &quot;self-&lt;get(<i>key</i>)&quot; and &quot;self-&lt;set(<i>key</i>, <i>value</i>)&quot; methods. <p>Also includes Class::Accessor::Fast, which creates direct hash keys accessors without calling get and set methods.</p> </dd> 
<dt>Emulator</dt> 
<dd>Yes, but only for the Fast variation; see Class::MakeMethods::Emulator::AccessorFast.</dd> 
<dt>Example</dt> 
<dd> <pre>  package MyObject;
  @ISA = qw(Class::Accessor);
  MyObject-&gt;mk_accessors(qw( simple ordered mapping obj_ref ));
    </pre> </dd>
</dl> <h3>Class::Class</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 1/00.</dd> 
<dt>Usage</dt> 
<dd>Inherit and fill %MEMBERS hash; methods created when first object is created</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various accessors.</dd> 
<dt>Extensible</dt> 
<dd>No.</dd> 
<dt>Example</dt> 
<dd>Usage is similar to Class::Struct:  <pre>  package MyObject;
  use Class::Class; 
  @ISA = qw(Class::Class);
  %MEMBERS = ( 
    simple  =&gt; '$',
    ordered =&gt; '@',
    mapping =&gt; '%',
    obj_ref =&gt; 'FooObject' 
  );
    </pre> </dd> 
<dt>Other Method Types</dt> 
<dd>Provides a <b>polymorph()</b> method that is similar to Class::Method's &quot;ClassName:class_name -require&quot;.</dd>
</dl> <h3>Class::Constructor</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 11/01.</dd> 
<dt>Usage</dt> 
<dd>Inherit and call function with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Cleanly.</dd> 
<dt>Standard Methods</dt> 
<dd>Hash constructor, with bells.</dd> 
<dt>Extensible</dt> 
<dd>No.</dd> 
<dt>Emulator</dt> 
<dd>No, but possible.</dd> 
<dt>Example</dt> 
<dd> <pre>  package MyObject;
  @ISA = qw(Class::Constructor);
  MyObject-&gt;mk_constructor( Name =&gt; 'new' );
    </pre> </dd>
</dl> <h3>Class::Classgen</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 12/00.</dd> 
<dt>Usage</dt> 
<dd>Pre-processor run against declaration files.</dd> 
<dt>Mechanism</dt> 
<dd>Assembles and saves code file</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes. (I think.)</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various accessors.</dd> 
<dt>Extensible</dt> 
<dd>No. (I think.)</dd> 
<dt>Example</dt> 
<dd> <pre>  header:
      package MyObject;
  variables:
      $simple
      @ordered
      %mapping
      $obj_ref
    </pre> </dd>
</dl> <h3>Class::Contract</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 5/01.</dd> 
<dt>Usage</dt> 
<dd>Call function with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Scalar reference with external data storage.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various accessors.</dd> 
<dt>Extensible</dt> 
<dd>Yes. (I think.)</dd> 
<dt>Comments</dt> 
<dd>Supports pre- and post-conditions, class invariants, and other software engineering goodies.</dd> 
<dt>Example</dt> 
<dd> <pre>  package MyObject;
  use Class::Contract;
  contract {
    ctor 'new';
    attr 'simple'  =&gt; SCALAR;
    attr 'ordered' =&gt; ARRAY;  
    attr 'mapping' =&gt; HASH;   
    attr 'obj_ref' =&gt; 'FooObject';   
  }
    </pre> </dd>
</dl> <h3>Class::Data::Inheritable</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 4/00.</dd> 
<dt>Usage</dt> 
<dd>Inherit and call function with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Class data, with inheritance.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes, specifically.</dd> 
<dt>Standard Methods</dt> 
<dd>Scalar accessors.</dd> 
<dt>Extensible</dt> 
<dd>No.</dd> 
<dt>Example</dt> 
<dd>Usage is similar to Class::Accessor:  <pre>  package MyObject;
  @ISA = qw(Class::Data::Inheritable);
  MyObject-&gt;mk_classdata(qw( simple ordered mapping obj_ref ));
    </pre> </dd> 
<dt>Emulator</dt> 
<dd>Yes, Class::MakeMethods::Emulator::Inheritable, passes original test suite.</dd>
</dl> <h3>Class::Delegate</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Uploaded 12/0.</dd> 
<dt>Comments</dt> 
<dd>I have not yet reviewed this module in detail.</dd>
</dl> <h3>Class::Delegation</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Uploaded 12/01.</dd> 
<dt>Comments</dt> 
<dd>I have not yet reviewed this module in detail.</dd>
</dl> <h3>Class::Generate</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 11/00.</dd> 
<dt>Usage</dt> 
<dd>Call function with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Assembles and evals code string, or saves code file.</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and accessors (scalar, array, hash, object, object array, etc).</dd> 
<dt>Extensible</dt> 
<dd>Unknown.</dd> 
<dt>Comments</dt> 
<dd>Handles private/protected limitations, pre and post conditions, assertions, and more.</dd> 
<dt>Example</dt> 
<dd>Usage is similar to Class::Struct:  <pre>  package MyObject;
  use Class::Generate;
  class MyObject =&gt; [ 
    simple  =&gt; '$',
    ordered =&gt; '@',
    mapping =&gt; '%',
    obj_ref =&gt; 'FooObject' 
  ];
    </pre> </dd>
</dl> <h3>Class::Hook</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Uploaded 12/01.</dd> 
<dt>Comments</dt> 
<dd>I have not yet reviewed this module in detail.</dd>
</dl> <h3>Class::Holon</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Experimental/Alpha release 07/2001.</dd> 
<dt>Instance Type</dt> 
<dd>Hash, array, or flyweight-index.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>No. (I think.)</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and scalar accessors; flywieght objects also get scalar mutator methods.</dd> 
<dt>Extensible</dt> 
<dd>No. (I think.)</dd> 
<dt>Comments</dt> 
<dd>I'm not sure I understand the intent of this module; perhaps future versions will make this clearer....</dd>
</dl> <h3>Class::MethodMaker</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 1/01.</dd> 
<dt>Usage</dt> 
<dd>Import, or call function, with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Hash, Static.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various accessors.</dd> 
<dt>Extensible</dt> 
<dd>Yes.</dd> 
<dt>Example</dt> 
<dd>Usage is similar to Class::MakeMethods:  <pre>  package MyObject;
  use Class::MethodMaker (
    new     =&gt;   'new',
    get_set =&gt;   'simple',
    list    =&gt;   'ordered',
    hash    =&gt;   'mapping',
    object  =&gt; [ 'FooObject' =&gt; 'obj_ref' ],
  );
    </pre> </dd> 
<dt>Emulator</dt> 
<dd>Yes, Class::MakeMethods::Emulator::MethodMaker, passes original test suite.</dd>
</dl> <h3>Class::MakeMethods</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN.</dd> 
<dt>Usage</dt> 
<dd>Import, or call function, with declaration arguments; or if desired, make methods on-demand with Autoload, or declare subroutines with a special Attribute.</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Hash, Array, Scalar, Static, Class data, others.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various accessors.</dd> 
<dt>Extensible</dt> 
<dd>Yes.</dd> 
<dt>Example</dt> 
<dd>Usage is similar to Class::MethodMaker:  <pre>  package MyObject;
  use Class::MakeMethods::Hash (
    new    =&gt;   'new',
    scalar =&gt;   'simple',
    array  =&gt;   'ordered',
    hash   =&gt;   'mapping',
    object =&gt; [ 'obj_ref', { class=&gt;'FooObject' } ],
  );
    </pre> </dd>
</dl> <h3>Class::Maker</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 7/02.</dd> 
<dt>Usage</dt> 
<dd>Call function with declaration arguments.</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures (I think).</dd> 
<dt>Instance Type</dt> 
<dd>Hash (I think).</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Unknown.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various scalar and reference accessors.</dd> 
<dt>Extensible</dt> 
<dd>Unknown.</dd> 
<dt>Comments</dt> 
<dd>I haven't yet reviewed this module closely.</dd>
</dl> <h3>Class::SelfMethods</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 2/00.</dd> 
<dt>Usage</dt> 
<dd>Inherit; methods created via AUTOLOAD</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures (I think)</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and scalar/code accessors (see Comments).</dd> 
<dt>Extensible</dt> 
<dd>No.</dd> 
<dt>Comments</dt> 
<dd>Individual objects may be assigned a subroutine that will be called as a method on subsequent accesses. If an instance does not have a value for a given accessor, looks for a method defined with a leading underscore.</dd>
</dl> <h3>Class::Struct</h3>
<dl> 
<dt>Distribution</dt> 
<dd>Included in the standard Perl distribution. Replaces Class::Template.</dd> 
<dt>Usage</dt> 
<dd>Call function with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Assembles and evals code string</dd> 
<dt>Instance Type</dt> 
<dd>Hash or Array</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>No.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various accessors.</dd> 
<dt>Extensible</dt> 
<dd>No.  <pre>  package MyObject;
  use Class::Struct;
  struct( 
    simple  =&gt; '$',
    ordered =&gt; '@',
    mapping =&gt; '%',
    obj_ref =&gt; 'FooObject' 
  );
    </pre> </dd> 
<dt>Emulator</dt> 
<dd>Yes, Class::MakeMethods::Emulator::Struct.</dd>
</dl> <h3>Class::StructTemplate</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 12/00. <p>No documentation available.</p> </dd> 
<dt>Usage</dt> 
<dd>Unknown.</dd> 
<dt>Mechanism</dt> 
<dd>Unknown.</dd>
</dl> <h3>Class::Template</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Out of date.</dd> 
<dt>Usage</dt> 
<dd>Call function with declaration arguments (I think)</dd> 
<dt>Mechanism</dt> 
<dd>Assembles and evals code string (I think)</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Yes. (I think.)</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various accessors.</dd> 
<dt>Extensible</dt> 
<dd>No. (I think.)</dd> 
<dt>Example</dt> 
<dd>Usage is similar to Class::Struct:  <pre>  package MyObject;
  use Class::Template;
  members MyObject { 
    simple  =&gt; '$',
    ordered =&gt; '@',
    mapping =&gt; '%',
    obj_ref =&gt; 'FooObject' 
  };
    </pre> </dd>
</dl> <h3>Class::Virtual</h3>
<p>Generates methods that fail with a message indicating that they were not implemented by the subclass. (Cf. 'Template::Universal:croak -abstract'.)</p>
<p>Also provides a list of abstract methods that have not been implemented by a subclass.</p>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN. Last update 3/01.</dd> 
<dt>Extensible</dt> 
<dd>Unknown.</dd> 
<dt>Mechanism</dt> 
<dd>Uses Class::Data::Inheritable and installs additional closures.</dd>
</dl> <h3>CodeGen::PerlBean</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN.</dd> 
<dt>Usage</dt> 
<dd>Call function with declaration arguments.</dd> 
<dt>Mechanism</dt> 
<dd>Generates and writes source code to a file.</dd> 
<dt>Instance Type</dt> 
<dd>Hash (I think).</dd> 
<dt>Subclasses Cleanly</dt> 
<dd>Unknown.</dd> 
<dt>Standard Methods</dt> 
<dd>Constructor and various scalar and reference accessors.</dd> 
<dt>Extensible</dt> 
<dd>Unknown.</dd> 
<dt>Comments</dt> 
<dd>I haven't yet reviewed this module closely.</dd>
</dl> <h3>HTML::Mason::MethodMaker</h3>
<dl> 
<dt>Distribution</dt> 
<dd>CPAN.</dd> 
<dt>Usage</dt> 
<dd>Package import with declaration arguments</dd> 
<dt>Mechanism</dt> 
<dd>Generates and installs closures</dd> 
<dt>Instance Type</dt> 
<dd>Hash.</dd> 
<dt>Standard Methods</dt> 
<dd>Scalar accessors.</dd> 
<dt>Extensible</dt> 
<dd>No.</dd> 
<dt>Example</dt> 
<dd> <pre>  use HTML::Mason::MethodMaker ( 
    read_write =&gt; [ qw( simple ordered mapping obj_ref ) ] 
  );
    </pre> </dd>
</dl> <h2>TO DO</h2>
<p>The following modules are relevant but have not yet been cataloged above.</p> <h3>Attribute::Property</h3> <h3>Class::Accessor::Chained</h3> <h3>Class::Accessor::Lvalue</h3> <h3>Class::Accessor::Ref</h3> <h3>Class::AutoClass</h3> <h3>Class::Builder</h3> <h3>Class::Member</h3> <h3>Class::Trigger</h3> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p> <h2>CREDITS AND COPYRIGHT</h2> <h3>Developed By</h3>
<pre>  M. Simon Cavalletto, simonm@cavalletto.org
  Evolution Softworks, www.evoscript.org
</pre> <h3>Copyright</h3>
<p>Copyright 2002 Matthew Simon Cavalletto.</p>
<p>Portions copyright 2000, 2001 Evolution Online Systems, Inc.</p> <h3>License</h3>
<p>You may use, modify, and distribute this document under the same terms as Perl.</p>
