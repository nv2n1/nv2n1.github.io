---
title: "typetrait(3)"
name: "typetrait"
section: "3"
letter: "t"
url: "/docs/linux/man/3-typetrait/"
description: "FBB::TypeTrait – Type trait class"
---

<p>FBB::TypeTrait – Type trait class</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/typetrait&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::TypeTrait</b> is a traits class. It does not define any member functions or data members, but merely types. It can be used to determine the basic type and other characteristics of (const) plain, (const) pointer or (const) reference types. It was designed after Alexandrescu’s (2001) <i>TypeTraits</i> template class.</p>
<p>The <b>FBB::LpromotesR</b> class template is used to determine, compile-time, whether its second (right-hand side) template type can be promoted to its first (left-hand side) template type.</p>
<p>The <b>FBB::Use</b> class template expects two typenames <i>LHS</i> and <i>RHS</i> and defines <i>typename Use&lt;LHS, RHS&gt;::type</i> as <i>LHS</i> if <i>RHS</i> can be promoted to <i>LHS</i> or it defines <i>typename Use&lt;LHS, RHS&gt;::type</i> as <i>RHS</i>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>TypeTrait&lt;TYPE&gt;</h2>
<p><b>TYPE</b> is the template type parameter whose characteristics must be determined.</p>
<p><i>TypeTrait&lt;TYPE&gt;</i> defines the type <i>Plain</i>: the plain type (the type without const, pointer, reference type indication) of any const or non-const plain, pointer, lvalue- or rvalue-reference type.</p>
<p><i>TypeTrait&lt;TYPE&gt;</i> defines the following <i>bool</i> values:</p>
<dl> 
<dt>o</dt> 
<dd><i>isClass</i>: <i>true</i> if the template type argument represents a class (struct) type, <i>false</i> otherwise.</dd> 
<dt>o</dt> 
<dd><i>isConst</i>: <i>true</i> if the template type argument represents a const type, <i>false</i> otherwise.</dd> 
<dt>o</dt> 
<dd><i>isPointer</i>: <i>true</i> if the template type argument represents a pointer type, <i>false</i> otherwise.</dd> 
<dt>o</dt> 
<dd><i>isR_Ref</i>: <i>true</i> if the template type argument represents a rvalue reference type, <i>false</i> otherwise.</dd> 
<dt>o</dt> 
<dd><i>isRef</i>: <i>true</i> if the template type argument represents an lvalue reference type, <i>false</i> otherwise.  </dd>
</dl> <h2>LpromotesR&lt;LeftType, RightType&gt;</h2>
<p><i>LpromotesR&lt;LeftType, RightType&gt;</i> defines the enum constant <i>yes</i> as 1 if an <i>RightType</i> argument can be promoted to <i>LeftType</i> value or object. The enum value <i>yes</i> is defined as 0 if no such constructor is available or if such a constructor is defined using the <i>explicit</i> keyword.</p> <h2>EXAMPLES</h2>
<p>Here is an example using <i>LpromotesR</i>:</p>
<pre>    int main()
    {
        cout &lt;&lt; &quot;string promotes char const *: &quot; &lt;&lt;
                LpromotesR&lt;string, char const *&gt;::yes &lt;&lt; ’\n’;  // 1
        cout &lt;&lt; &quot;string promotes string &quot; &lt;&lt;
                LpromotesR&lt;string, string&gt;::yes &lt;&lt; ’\n’;        // 1
        cout &lt;&lt; &quot;char const * promotes string &quot; &lt;&lt;
                LpromotesR&lt;char const *, string&gt;::yes &lt;&lt; ’\n’;  // 0
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/typetrait</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7) <br/> Alexandrescu A. (2001) <b>Modern C++ Design</b>, Addison-Wesley, Boston.</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
