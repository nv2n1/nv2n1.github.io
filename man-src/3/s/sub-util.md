---
title: "Sub::Util(3)"
name: "sub-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-util/"
description: "Sub::Util – A selection of utility subroutines for subs and CODE references"
---

<p>Sub::Util – A selection of utility subroutines for subs and CODE references</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sub::Util qw( prototype set_prototype subname set_subname );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sub::Util&quot; contains a selection of utility subroutines that are useful for operating on subs and CODE references.</p>
<p>The rationale for inclusion in this module is that the function performs some work for which an XS implementation is essential because it cannot be implemented in Pure Perl, and which is sufficiently-widely used across CPAN that its popularity warrants inclusion in a core module, which this is.</p> <h2>FUNCTIONS</h2> <h3>prototype</h3>
<pre>    my $proto = prototype( $code )
</pre>
<p><i>Since version 1.40.</i></p>
<p>Returns the prototype of the given $code reference, if it has one, as a string. This is the same as the &quot;CORE::prototype&quot; operator; it is included here simply for symmetry and completeness with the other functions.</p> <h3>set_prototype</h3>
<pre>    my $code = set_prototype $prototype, $code;
</pre>
<p><i>Since version 1.40.</i></p>
<p>Sets the prototype of the function given by the $code reference, or deletes it if $prototype is &quot;undef&quot;. Returns the $code reference itself.</p>
<p><i>Caution</i>: This function takes arguments in a different order to the previous copy of the code from &quot;Scalar::Util&quot;. This is to match the order of &quot;set_subname&quot;, and other potential additions in this file. This order has been chosen as it allows a neat and simple chaining of other &quot;Sub::Util::set_*&quot; functions as might become available, such as:</p>

<pre> my $code =
    set_subname   name_here =&gt;
    set_prototype '&amp;@'      =&gt;
    set_attribute ':lvalue' =&gt;
       sub { ...... };
</pre> <h3>subname</h3>
<pre>    my $name = subname( $code )
</pre>
<p><i>Since version 1.40.</i></p>
<p>Returns the name of the given $code reference, if it has one. Normal named subs will give a fully-qualified name consisting of the package and the localname separated by &quot;::&quot;. Anonymous code references will give &quot;__ANON__&quot; as the localname. If the package the code was compiled in has been deleted (e.g. using &quot;delete_package&quot; from Symbol), &quot;__ANON__&quot; will be returned as the package name. If a name has been set using &quot;set_subname&quot;, this name will be returned instead.</p>
<p>This function was inspired by &quot;sub_fullname&quot; from Sub::Identify. The remaining functions that &quot;Sub::Identify&quot; implements can easily be emulated using regexp operations, such as</p>

<pre> sub get_code_info { return (subname $_[0]) =~ m/^(.+)::(.*?)$/ }
 sub sub_name      { return (get_code_info $_[0])[0] }
 sub stash_name    { return (get_code_info $_[0])[1] }
</pre>
<p><i>Users of Sub::Name beware</i>: This function is <b>not</b> the same as &quot;Sub::Name::subname&quot;; it returns the existing name of the sub rather than changing it. To set or change a name, see instead &quot;set_subname&quot;.</p> <h3>set_subname</h3>
<pre>    my $code = set_subname $name, $code;
</pre>
<p><i>Since version 1.40.</i></p>
<p>Sets the name of the function given by the $code reference. Returns the $code reference itself. If the $name is unqualified, the package of the caller is used to qualify it.</p>
<p>This is useful for applying names to anonymous CODE references so that stack traces and similar situations, to give a useful name rather than having the default of &quot;__ANON__&quot;. Note that this name is only used for this situation; the &quot;set_subname&quot; will not install it into the symbol table; you will have to do that yourself if required.</p>
<p>However, since the name is not used by perl except as the return value of &quot;caller&quot;, for stack traces or similar, there is no actual requirement that the name be syntactically valid as a perl function name. This could be used to attach extra information that could be useful in debugging stack traces.</p>
<p>This function was copied from &quot;Sub::Name::subname&quot; and renamed to the naming convention of this module.</p> <h2>AUTHOR</h2>
<p>The general structure of this module was written by Paul Evans &lt;leonerd@leonerd.org.uk&gt;.</p>
<p>The XS implementation of &quot;set_subname&quot; was copied from Sub::Name by Matthijs van Duin &lt;xmath@cpan.org&gt;</p>
