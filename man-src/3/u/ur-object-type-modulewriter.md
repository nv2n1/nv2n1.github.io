---
title: "UR::Object::Type::ModuleWriter(3)"
name: "ur-object-type-modulewriter"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-type-modulewriter/"
description: "UR::Object::Type::ModuleWriter – Helper module for UR::Object::Type responsible for writing Perl modules"
---

<p>UR::Object::Type::ModuleWriter – Helper module for UR::Object::Type responsible for writing Perl modules</p> <h2>DESCRIPTION</h2>
<p>Subroutines within this module actually live in the UR::Object::Type namespace; this module is just a convienent place to collect them. The Module Writer is used by the class updater system ((UR::Namespace::Command::Update::Classes and 'ur update classes) to add, remove and alter the Perl modules behind the classes within a Namespace.</p> <h2>METHODS</h2>
<dl> 
<dt>resolve_module_header_source</dt> 
<dd> <pre>  $classobj-&gt;resolve_module_header_source();
    </pre> <p>Returns a string that represents a fully-formed class definition the the given class metaobject $classobj.</p> </dd> 
<dt>resolve_class_description_perl</dt> 
<dd> <pre>  $classobj-&gt;resolve_class_description_perl()
    </pre> <p>Used by <b>resolve_module_header_source()</b>. This method inspects all the applicable properties of the class metaobject and builds up a string that gets inserted between the {...} of the class definition string.</p> </dd> 
<dt>rewrite_module_header</dt> 
<dd> <pre>  $classobj-&gt;rewrite_module_header();
    </pre> <p>This method rewrites an existing Perl module file in place for the class metaobject, or creates a new file if one does not already exist.</p> </dd> 
<dt>module_base_name</dt> 
<dd>Returns the pathname of the class's module relative to the top level directory of that class's Namespace.</dd> 
<dt>module_path</dt> 
<dd>Returns the fully qualified pathname of the class's module.</dd> 
<dt>module_source_lines</dt> 
<dd>Returns the text of the class's Perl module as a list of strings.</dd> 
<dt>module_source</dt> 
<dd>Returns the text of the class's Perl module as a single string.</dd> 
<dt>module_header_positions</dt> 
<dd>Returns a 3-element list ($begin, $end, $use) where $begin is the line number where the class header begins. $end is the line number where it ends. $use is the line number where the module declares that it use's a Namespace.</dd> 
<dt>module_header_source_lines</dt> 
<dd>Returns the text of the class's Perl module source where the class definition is as a list of strings.</dd> 
<dt>module_header_source</dt> 
<dd>Returns the text of the class's Perl module source where the class definition is as a single string.</dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Object::Type, UR::Object::Type::Initializer</p>
