---
title: "HTML::Mason::Component(3)"
name: "html-mason-component"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-component/"
description: "HTML::Mason::Component – Mason Component Class"
---

<p>HTML::Mason::Component – Mason Component Class</p> <h2>SYNOPSIS</h2>
<pre><code>    my $comp1 = $m-&gt;current_comp;
    my $comp2 = $m-&gt;callers(1);
    my $comp3 = $m-&gt;fetch_comp('foo/bar');
    foreach ($comp1,$comp2,$comp3) {
       print "My name is ".$_-&gt;title.".\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Mason uses the Component class to store components loaded into memory. Components come from three distinct sources:</p>
<dl> 
<dt>1.</dt> 
<dd>File-based: loaded from a source or object file.</dd> 
<dt>2.</dt> 
<dd>Subcomponents: embedded components defined with the &quot;&lt;%def&gt;&quot; or &quot;&lt;%method&gt;&quot; tags.</dd> 
<dt>3.</dt> 
<dd>Anonymous: created on-the-fly with the &quot;make_component&quot; Interp method.</dd>
</dl>
<p>Some of the methods below return different values (or nothing at all) depending on the component type.</p>
<p>The component API is primarily useful for introspection, e.g. &quot;what component called me&quot; or &quot;does the next component take a certain argument&quot;. You can build complex Mason sites without ever dealing directly with a component object.</p> <h3>CREATING AND ACCESSING COMPONENTS</h3>
<p>Common ways to get handles on existing component objects include the Request-&gt;current_comp, Request-&gt;callers, and Request-&gt;fetch_comp methods.</p>
<p>There is no published &quot;new&quot; method, because creating a component requires an Interpreter. Use the make_component method to create a new component dynamically.</p>
<p>Similarly, there is no &quot;execute&quot; or &quot;call&quot; method, because calling a component requires a request. All of the interfaces for calling a component (&quot;&lt;&amp; &amp;&gt;&quot;, &quot;$m-&gt;comp&quot;, &quot;$interp-&gt;exec&quot;) which normally take a component path will also take a component object.</p> <h2>METHODS</h2>
<dl> 
<dt>attr (name)</dt> 
<dd>Looks for the specified attribute in this component and its parents, returning the first value found. Dies with an error if not found. Attributes are declared in the &quot;&lt;%attr&gt;&quot; section.</dd> 
<dt>attr_if_exists (name)</dt> 
<dd>This method works exactly like the one above but returns undef if the attribute does not exist.</dd> 
<dt>attr_exists (name)</dt> 
<dd>Returns true if the specified attribute exists in this component or one of its parents, undef otherwise.</dd> 
<dt>attributes</dt> 
<dd>Returns a hashref containing the attributes defined in this component, with the attribute names as keys. This does not return attributes inherited from parent components.</dd> 
<dt>call_method (name, args...)</dt> 
<dd>Looks for the specified user-defined method in this component and its parents, calling the first one found. Dies with an error if not found. Methods are declared in the &quot;&lt;%method&gt;&quot; section.</dd> 
<dt>create_time</dt> 
<dd>A synonym for load_time (deprecated).</dd> 
<dt>declared_args</dt> 
<dd>Returns a reference to a hash of hashes representing the arguments declared in the &quot;&lt;%args&gt;&quot; section. The keys of the main hash are the variable names including prefix (e.g. $foo, @list). Each secondary hash contains:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>'default': the string specified for default value (e.g. 'fido') or undef if none specified. Note that in general this is not the default value itself but rather a Perl expression that gets evaluated every time the component runs.</dd>
</dl> <p>For example:</p>

<pre>  # does $comp have an argument called $fido?
  if (exists($comp-&gt;declared_args-&gt;{'$fido'})) { ... }
  # does $fido have a default value?
  if (defined($comp-&gt;declared_args-&gt;{'$fido'}-&gt;{default})) { ... }
</pre> <dl> 
<dt>dir_path</dt> 
<dd>Returns the component's notion of a current directory, relative to the component root; this is used to resolve relative component paths. For file-based components this is the full component path minus the filename. For subcomponents this is the same as the component that defines it. Undefined for anonymous components.</dd> 
<dt>flag (name)</dt> 
<dd>Returns the value for the specified system flag. Flags are declared in the &quot;&lt;%flags&gt;&quot; section and affect the behavior of the component. Unlike attributes, flags values do not get inherited from parent components.</dd> 
<dt>is_subcomp</dt> 
<dd>Returns true if this is a subcomponent of another component. For historical reasons, this returns true for both methods and subcomponents.</dd> 
<dt>is_method</dt> 
<dd>Returns true if this is a method.</dd> 
<dt>is_file_based</dt> 
<dd>Returns true if this component was loaded from a source or object file.</dd> 
<dt>load_time</dt> 
<dd>Returns the time (in Perl <b>time()</b> format) when this component object was created.</dd> 
<dt>method_exists (name)</dt> 
<dd>Returns true if the specified user-defined method exists in this component or one of its parents, undef otherwise.</dd> 
<dt>methods</dt> 
<dd>This method works exactly like the subcomps method, but it returns methods, not subcomponents. This does not return methods inherited from parent components. <p>Methods are declared in &quot;&lt;%method&gt;&quot; sections.</p> </dd> 
<dt>name</dt> 
<dd>Returns a short name of the component. For file-based components this is the filename without the path. For subcomponents this is the name specified in &quot;&lt;%def&gt;&quot;. Undefined for anonymous components.</dd> 
<dt>object_file</dt> 
<dd>Returns the object filename for this component.</dd> 
<dt>parent</dt> 
<dd>Returns the parent of this component for inheritance purposes, by default the nearest &quot;autohandler&quot; in or above the component's directory. Can be changed via the &quot;inherit&quot; flag.</dd> 
<dt>path</dt> 
<dd>Returns the entire path of this component, relative to the component root.</dd> 
<dt>scall_method (name, args...)</dt> 
<dd>Like item_call_method, but returns the method output as a string instead of printing it. (Think sprintf versus printf.) The method's return value, if any, is discarded.</dd> 
<dt>subcomps</dt> 
<dd>With no arguments, returns a hashref containing the subcomponents defined in this component, with names as keys and component objects as values. With one argument, returns the subcomponent of that name or undef if no such subcomponent exists. e.g.  <pre>    if (my $subcomp = $comp-&gt;subcomps('.link')) {
        ...
    }
    </pre> <p>Subcomponents are declared in &quot;&lt;%def&gt;&quot; sections.</p> </dd> 
<dt>title</dt> 
<dd>Returns a printable string denoting this component. It is intended to uniquely identify a component within a given interpreter although this is not 100% guaranteed. Mason uses this string in error messages, among other places. <p>For file-based components this is the component path. For subcomponents this is &quot;parent_component_path:subcomponent_name&quot;. For anonymous components this is a unique label like &quot;[anon 17]&quot;.</p> </dd>
</dl> <h2>FILE-BASED METHODS</h2>
<p>The following methods apply only to file-based components (those loaded from source or object files). They return undef for other component types.</p>
<dl> 
<dt>source_file</dt> 
<dd>Returns the source filename for this component.</dd> 
<dt>source_dir</dt> 
<dd>Returns the directory of the source filename for this component.</dd>
</dl>
