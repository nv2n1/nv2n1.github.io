---
title: "UR::Object::Tag(3)"
name: "ur-object-tag"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-tag/"
description: "UR::Object::Tag – Transitory attribute tags for a UR::Object at a given time."
---

<p>UR::Object::Tag – Transitory attribute tags for a UR::Object at a given time.</p> <h2>SYNOPSIS</h2>
<pre><code>  if (my @attribs = grep { $_-&gt;type eq 'invalid' } $obj-&gt;attribs()) {
      print $obj-&gt;display_name . " has invalid attributes.  They are:\n";
      for my $atrib (@attribs) {
          print join(",",$attrib-&gt;properties) . ":" . $attrib-&gt;desc . "\n";
      }
  }
  Project H_NHF00 has invalid attributes, they are:
  project_subdirectory : Directory does not exist.
  target, status : Target cannot be null for projects with an active status.</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class are created by <b>create_attribs()</b> on classes derived from UR::Object. They are retrieved by UR::Object-&gt;<b>attribs()</b>.</p> <h2>INHERITANCE</h2>
<p>This class inherits from UR::ModuleBase.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt>type</dt> 
<dd>A single-word description of the attribute which categorizes the attribute. Common attribute types are:</dd>
</dl> <dl> 
<dt>invalid</dt> 
<dd>Set when the object has invalid properties and cannot be saved.</dd> 
<dt>changed</dt> 
<dd>Set when the object is different than its &quot;saved&quot; version.</dd> 
<dt>hidden</dt> 
<dd>Set when the object has properties which should not be shown.</dd> 
<dt>editable</dt> 
<dd>Set when some part of the object is editable in the current context.</dd> 
<dt>warning</dt> 
<dd>Set when a warning about the state of the object is in effect.</dd> 
<dt>match</dt> 
<dd>Set when a search which is in effect matches this object's property(s).</dd> 
<dt>comment</dt> 
<dd>Set when this attribute is just an informational message.</dd>
</dl> 
<dl> 
<dt>properties</dt> 
<dd>A list of properties to which the attribute applies. This is null when the attribute applies to the whole object, but typically returns one property name. Occasionally, it returns more than one property. Very rarely (currently never), the property may be in the form of an arrayref like: [ class_name, id, property_name ], in which case the property may actually be that of another related object.</dd> 
<dt>desc</dt> 
<dd>A string of text giving detail to the attribute.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>create</dt> 
<dd>Makes a new UR::Object::Tag.</dd> 
<dt>delete</dt> 
<dd>Throws one away.</dd> 
<dt>filter</dt> 
<dd>Sets/gets a filter to be applied to all attribute lists returned in the application. This gives the application developer final veto power over expressed attributes in the app. In most cases, developers will write view components which use attributes, and will ignore them rather than plug-in at this low level to augment/mangle/suppress. <p>The filter will be given an object reference and a reference to an array of attributes which are tentatively to be delivered for the object.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>UR::Object</b>(3)</p>
