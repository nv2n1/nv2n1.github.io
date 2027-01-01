---
title: "eoi(3)"
name: "eoi"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eoi/"
description: "FBB::Eoi – std::streambuf class offering an eoi manipulator"
---

<p>FBB::Eoi – std::streambuf class offering an eoi manipulator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/eoi&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The class <i>Eoi</i> inherits from <i>std::streambuf</i> and may therefore be used as a base class of classes specializing <i>std::streambuf</i>. It is particularly useful for classes implementing output operations, as it can be used to specify the `true end’ of the generated output. E.g., an <i>std::istream in</i> object may insert its content into a <i>std::ostream out</i> object using the familiar <i>out &lt;&lt; in.rdbuf()</i> expression, but that doesn’t allow <i>out</i> to conclude that it has received all of its information. Sometimes additional actions are required to complete the output (this happens with, e.g., <i>EncryptBuf</i> objects (cf. <b>encryptbuf</b>(3bobcat)) where after encrypting all input padding characters may have to be added to the encrypted document). If <i>out</i> is initialized with the address of an <i>EncryptBuf</i> <i>std::streambuf</i> then the true end of the input can be indicated by inserting the <i>eoi</i> manipulator. The resulting expression becomes <i>std::cout &lt;&lt;</i> <i>in.rdbuf() &lt;&lt; eoi</i>, and the manipulator ensures that the correct padding is handled.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>std::streambuf</i></p> <h2>PROTECTED CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>Eoi()</b>: <br/> Analogously to <i>std::streambuf</i> only a default protected constructor is available.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <i>std:streambuf</i> are available, as <b>FBB::Eoi</b> inherits from these classes.</p> <h2>VIRTUAL MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>virtual void eoi_()</b>: <br/> The virtual member function <i>eoi_</i> is a private member that can be overridden by derived classes. By default it performs no actions.  </dd>
</dl> <h2>MANIPULATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;FBB::eoi(std::ostream &amp;out)</b>: <br/> The <i>eoi</i> manipulator can be inserted into the <i>ostream</i> using a streambuf which is inherited from <i>FBB::EoiBuf</i> to stop further insertions into the <i>ostream</i>. If it is inserted into a plain <i>std::ostream</i> nothing happens.</dd> 
 
<dd><i>eoi</i> can also be called as a function, receiving the stream that uses an <i>FBB::EoiBuf</i> as its <i>streambuf</i>. By default the <i>eoi</i> manipulator performs no actions. To use the manipulator in a class derived from <i>EoiBuf</i> the following approach can be used: <pre>    1. define a tt(bool d_eoi) data member, initialized to tt(false);
    2. define a tt(void eoi_() override) member;
    3. tt(eoi_) returns if tt(d_eoi == true), otherwise:
    4. it sets tt(d_eoi) to tt(true) and performs the actions normally
        performed by the class’s destructor;
    5. the class’s destructor calls tt(eoi_()).
        </pre>  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the example provided in the <i>osymcryptstream</i>(3bobcat) man-page</p> <h2>FILES</h2>
<p><i>bobcat/eoi</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>eoibuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
