---
title: "Class::Inspector(3)"
name: "class-inspector"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-inspector/"
description: "Class::Inspector – Get information about a class and its structure"
---

<p>Class::Inspector – Get information about a class and its structure</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::Inspector;
  
  # Is a class installed and/or loaded
  Class::Inspector-&gt;installed( 'Foo::Class' );
  Class::Inspector-&gt;loaded( 'Foo::Class' );
  
  # Filename related information
  Class::Inspector-&gt;filename( 'Foo::Class' );
  Class::Inspector-&gt;resolved_filename( 'Foo::Class' );
  
  # Get subroutine related information
  Class::Inspector-&gt;functions( 'Foo::Class' );
  Class::Inspector-&gt;function_refs( 'Foo::Class' );
  Class::Inspector-&gt;function_exists( 'Foo::Class', 'bar' );
  Class::Inspector-&gt;methods( 'Foo::Class', 'full', 'public' );
  
  # Find all loaded subclasses or something
  Class::Inspector-&gt;subclasses( 'Foo::Class' );</code></pre><h2>DESCRIPTION</h2>
<p>Class::Inspector allows you to get information about a loaded class. Most or all of this information can be found in other ways, but they aren't always very friendly, and usually involve a relatively high level of Perl wizardry, or strange and unusual looking code. Class::Inspector attempts to provide an easier, more friendly interface to this information.</p> <h2>METHODS</h2> <h3>installed</h3>
<pre> my $bool = Class::Inspector-&gt;installed($class);
</pre>
<p>The &quot;installed&quot; static method tries to determine if a class is installed on the machine, or at least available to Perl. It does this by wrapping around &quot;resolved_filename&quot;.</p>
<p>Returns true if installed/available, false if the class is not installed, or &quot;undef&quot; if the class name is invalid.</p> <h3>loaded</h3>
<pre> my $bool = Class::Inspector-&gt;loaded($class);
</pre>
<p>The &quot;loaded&quot; static method tries to determine if a class is loaded by looking for symbol table entries.</p>
<p>This method it uses to determine this will work even if the class does not have its own file, but is contained inside a single file with multiple classes in it. Even in the case of some sort of run-time loading class being used, these typically leave some trace in the symbol table, so an Autoload or Class::Autouse-based class should correctly appear loaded.</p>
<p>Returns true if the class is loaded, false if not, or &quot;undef&quot; if the class name is invalid.</p> <h3>filename</h3>
<pre> my $filename = Class::Inspector-&gt;filename($class);
</pre>
<p>For a given class, returns the base filename for the class. This will NOT be a fully resolved filename, just the part of the filename BELOW the @INC entry.</p>

<pre>  print Class-&gt;filename( 'Foo::Bar' );
  &gt; Foo/Bar.pm
</pre>
<p>This filename will be returned with the right separator for the local platform, and should work on all platforms.</p>
<p>Returns the filename on success or &quot;undef&quot; if the class name is invalid.</p> <h3>resolved_filename</h3>
<pre> my $filename = Class::Inspector-&gt;resolved_filename($class);
 my $filename = Class::Inspector-&gt;resolved_filename($class, @try_first);
</pre>
<p>For a given class, the &quot;resolved_filename&quot; static method returns the fully resolved filename for a class. That is, the file that the class would be loaded from.</p>
<p>This is not necessarily the file that the class WAS loaded from, as the value returned is determined each time it runs, and the @INC include path may change.</p>
<p>To get the actual file for a loaded class, see the &quot;loaded_filename&quot; method.</p>
<p>Returns the filename for the class, or &quot;undef&quot; if the class name is invalid.</p> <h3>loaded_filename</h3>
<pre> my $filename = Class::Inspector-&gt;loaded_filename($class);
</pre>
<p>For a given loaded class, the &quot;loaded_filename&quot; static method determines (via the %INC hash) the name of the file that it was originally loaded from.</p>
<p>Returns a resolved file path, or false if the class did not have it's own file.</p> <h3>functions</h3>
<pre> my $arrayref = Class::Inspector-&gt;functions($class);
</pre>
<p>For a loaded class, the &quot;functions&quot; static method returns a list of the names of all the functions in the classes immediate namespace.</p>
<p>Note that this is not the METHODS of the class, just the functions.</p>
<p>Returns a reference to an array of the function names on success, or &quot;undef&quot; if the class name is invalid or the class is not loaded.</p> <h3>function_refs</h3>
<pre> my $arrayref = Class::Inspector-&gt;function_refs($class);
</pre>
<p>For a loaded class, the &quot;function_refs&quot; static method returns references to all the functions in the classes immediate namespace.</p>
<p>Note that this is not the METHODS of the class, just the functions.</p>
<p>Returns a reference to an array of &quot;CODE&quot; refs of the functions on success, or &quot;undef&quot; if the class is not loaded.</p> <h3>function_exists</h3>
<pre> my $bool = Class::Inspector-&gt;function_exists($class, $functon);
</pre>
<p>Given a class and function name the &quot;function_exists&quot; static method will check to see if the function exists in the class.</p>
<p>Note that this is as a function, not as a method. To see if a method exists for a class, use the &quot;can&quot; method for any class or object.</p>
<p>Returns true if the function exists, false if not, or &quot;undef&quot; if the class or function name are invalid, or the class is not loaded.</p> <h3>methods</h3>
<pre> my $arrayref = Class::Inspector-&gt;methods($class, @options);
</pre>
<p>For a given class name, the &quot;methods&quot; static method will returns ALL the methods available to that class. This includes all methods available from every class up the class' @ISA tree.</p>
<p>Returns a reference to an array of the names of all the available methods on success, or &quot;undef&quot; if the class name is invalid or the class is not loaded.</p>
<p>A number of options are available to the &quot;methods&quot; method that will alter the results returned. These should be listed after the class name, in any order.</p>

<pre>  # Only get public methods
  my $method = Class::Inspector-&gt;methods( 'My::Class', 'public' );
</pre>
<dl> 
<dt>public</dt> 
<dd>The &quot;public&quot; option will return only 'public' methods, as defined by the Perl convention of prepending an underscore to any 'private' methods. The &quot;public&quot; option will effectively remove any methods that start with an underscore.</dd> 
<dt>private</dt> 
<dd>The &quot;private&quot; options will return only 'private' methods, as defined by the Perl convention of prepending an underscore to an private methods. The &quot;private&quot; option will effectively remove an method that do not start with an underscore. <p><b>Note: The </b><b>&quot;public&quot;</b><b> and </b><b>&quot;private&quot;</b><b> options are mutually exclusive</b></p> </dd> 
<dt>full</dt> 
<dd>&quot;methods&quot; normally returns just the method name. Supplying the &quot;full&quot; option will cause the methods to be returned as the full names. That is, instead of returning &quot;[ 'method1', 'method2', 'method3' ]&quot;, you would instead get &quot;[ 'Class::method1', 'AnotherClass::method2', 'Class::method3' ]&quot;.</dd> 
<dt>expanded</dt> 
<dd>The &quot;expanded&quot; option will cause a lot more information about method to be returned. Instead of just the method name, you will instead get an array reference containing the method name as a single combined name, a la &quot;full&quot;, the separate class and method, and a CODE ref to the actual function ( if available ). Please note that the function reference is not guaranteed to be available. &quot;Class::Inspector&quot; is intended at some later time, to work with modules that have some kind of common run-time loader in place ( e.g &quot;Autoloader&quot; or &quot;Class::Autouse&quot; for example. <p>The response from &quot;methods( 'Class', 'expanded' )&quot; would look something like the following.</p>  <pre>  [
    [ 'Class::method1',   'Class',   'method1', \&amp;Class::method1   ],
    [ 'Another::method2', 'Another', 'method2', \&amp;Another::method2 ],
    [ 'Foo::bar',         'Foo',     'bar',     \&amp;Foo::bar         ],
  ]
    </pre> </dd>
</dl> <h3>subclasses</h3>
<pre> my $arrayref = Class::Inspector-&gt;subclasses($class);
</pre>
<p>The &quot;subclasses&quot; static method will search then entire namespace (and thus <b>all</b> currently loaded classes) to find all classes that are subclasses of the class provided as a the parameter.</p>
<p>The actual test will be done by calling &quot;isa&quot; on the class as a static method. (i.e. &quot;My::Class-&gt;isa($class)&quot;.</p>
<p>Returns a reference to a list of the loaded classes that match the class provided, or false is none match, or &quot;undef&quot; if the class name provided is invalid.</p> <h2>SEE ALSO</h2>
<p>&lt;http://ali.as/&gt;, Class::Handle, Class::Inspector::Functions</p> <h2>AUTHOR</h2>
<p>Original author: Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Tom Wyant</p>
<p>Steffen Müller</p>
<p>Kivanc Yazan (KYZN)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2002-2019 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
