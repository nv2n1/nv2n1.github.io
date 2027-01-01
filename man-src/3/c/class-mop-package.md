---
title: "Class::MOP::Package(3)"
name: "class-mop-package"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-package/"
description: "Class::MOP::Package – Package Meta Object"
---

<p>Class::MOP::Package – Package Meta Object</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>The Package Protocol provides an abstraction of a Perl 5 package. A package is basically namespace, and this module provides methods for looking at and changing that namespace's symbol table.</p> <h2>METHODS</h2> <h3>Class::MOP::Package-&gt;initialize($package_name, %options)</h3>
<p>This method creates a new &quot;Class::MOP::Package&quot; instance which represents specified package. If an existing metaclass object exists for the package, that will be returned instead. No options are valid at the package level.</p> <h3>Class::MOP::Package-&gt;reinitialize($package, %options)</h3>
<p>This method forcibly removes any existing metaclass for the package before calling &quot;initialize&quot;. In contrast to &quot;initialize&quot;, you may also pass an existing &quot;Class::MOP::Package&quot; instance instead of just a package name as $package.</p>
<p>Do not call this unless you know what you are doing.</p> <h3>Class::MOP::Package-&gt;create($package, %options)</h3>
<p>Creates a new &quot;Class::MOP::Package&quot; instance which represents the specified package, and also does some initialization of that package. Currently, this just does the same thing as &quot;initialize&quot;, but is overridden in subclasses, such as &quot;Class::MOP::Class&quot;.</p> <h3>Class::MOP::Package-&gt;create_anon(%options)</h3>
<p>Creates a new anonymous package. Valid keys for %options are:</p>
<dl> 
<dt>&quot;cache&quot;</dt> 
<dd>If this will be &quot;true&quot; (the default is &quot;false&quot;), the instance will be cached in &quot;Class::MOP&quot;'s metaclass cache.</dd> 
<dt>&quot;weaken&quot;</dt> 
<dd>If this is &quot;true&quot; (the default &quot;true&quot; when cache is &quot;false&quot;), the instance stored in &quot;Class::MOP&quot;'s metaclass cache will be weakened, so that the anonymous package will be garbage collected when the returned instance goes out of scope.</dd>
</dl> <h3>$metapackage-&gt;is_anon</h3>
<p>Returns true if the package is an anonymous package.</p> <h3>$metapackage-&gt;name</h3>
<p>This is returns the package's name, as passed to the constructor.</p> <h3>$metapackage-&gt;namespace</h3>
<p>This returns a hash reference to the package's symbol table. The keys are symbol names and the values are typeglob references.</p> <h3>$metapackage-&gt;add_package_symbol($variable_name, $initial_value)</h3>
<p>This method accepts a variable name and an optional initial value. The $variable_name must contain a leading sigil.</p>
<p>This method creates the variable in the package's symbol table, and sets it to the initial value if one was provided.</p> <h3>$metapackage-&gt;get_package_symbol($variable_name)</h3>
<p>Given a variable name, this method returns the variable as a reference or undef if it does not exist. The $variable_name must contain a leading sigil.</p> <h3>$metapackage-&gt;get_or_add_package_symbol($variable_name)</h3>
<p>Given a variable name, this method returns the variable as a reference. If it does not exist, a default value will be generated if possible. The $variable_name must contain a leading sigil.</p> <h3>$metapackage-&gt;has_package_symbol($variable_name)</h3>
<p>Returns true if there is a package variable defined for $variable_name. The $variable_name must contain a leading sigil.</p> <h3>$metapackage-&gt;remove_package_symbol($variable_name)</h3>
<p>This will remove the package variable specified $variable_name. The $variable_name must contain a leading sigil.</p> <h3>$metapackage-&gt;remove_package_glob($glob_name)</h3>
<p>Given the name of a glob, this will remove that glob from the package's symbol table. Glob names do not include a sigil. Removing the glob removes all variables and subroutines with the specified name.</p> <h3>$metapackage-&gt;list_all_package_symbols($type_filter)</h3>
<p>This will list all the glob names associated with the current package. These names do not have leading sigils.</p>
<p>You can provide an optional type filter, which should be one of 'SCALAR', 'ARRAY', 'HASH', or 'CODE'.</p> <h3>$metapackage-&gt;get_all_package_symbols($type_filter)</h3>
<p>This works much like &quot;list_all_package_symbols&quot;, but it returns a hash reference. The keys are glob names and the values are references to the value for that name.</p> <h3>Class::MOP::Package-&gt;meta</h3>
<p>This will return a Class::MOP::Class instance for this class.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
