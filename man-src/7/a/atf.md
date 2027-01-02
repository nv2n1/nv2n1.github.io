---
title: "atf(7)"
name: "atf"
section: "7"
letter: "a"
url: "/docs/linux/man/7-atf/"
description: "ATF – introduction to the Automated Testing Framework"
---

<p><code>ATF</code> – introduction to the Automated Testing Framework</p> <h2>DESCRIPTION</h2>
<p>The Automated Testing Framework (<code>ATF</code>) is a <i>collection of libraries</i> to implement test programs in a variety of languages. These libraries all offer similar functionality and any test program written with them exposes a consistent user interface.</p>
<p>Test programs using the <code>ATF</code> libraries rely on a separate runtime engine to execute them in a deterministic fashion. The runtime engine isolates the test programs from the rest of the system and ensures some common side-effects are cleaned up. The runtime engine is also responsible for gathering the results of all tests and composing reports. The current runtime of choice is Kyua, described in kyua(1).</p>
<p>If your operating systems distributes <code>ATF</code>, it should also provide an introductory tests(7) manual page. You are encouraged to read it now.</p>
<p>The rest of this manual page serves as a cross-reference to all the other documentation shipped with <code>ATF</code>.</p> <h3>Language bindings</h3>
<dl> 
<dt>atf-c(3)</dt> 
<dd>C programming interface.</dd> 
<dt>atf-c++(3)</dt> 
<dd>C++ programming interface.</dd> 
<dt>atf-sh(3)</dt> 
<dd><a href="/docs/linux/man/1-sh/">sh</a>(1) programming interface.</dd>
</dl> <h3>Miscellaneous pages</h3>
<dl> 
<dt><a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4)</dt> 
<dd>Generic description of test cases, independent of the language they are implemented in.</dd> 
<dt>atf-test-program(1)</dt> 
<dd>Common interface provided by the test programs written using the <code>ATF</code> libraries.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kyua(1), tests(7)</p> <h2>HISTORY</h2>
<p><code>ATF</code> started as a Google Summer of Code 2007 project mentored by The NetBSD Foundation. Its original goal was to provide a testing framework for the NetBSD operating system, but it grew as an independent project because the framework itself did not need to be tied to a specific operating system.</p>
<p>Originally, <code>ATF</code> shipped the collection of libraries described in this manual page as well as a runtime engine. The runtime engine has since been replaced by Kyua and the old tools were removed in <code>0.20</code>, which shipped in early 2014.</p>
<p>As of late 2014, both FreeBSD and NetBSD ship <code>ATF</code> in their base systems and provide extensive test suites based on it.</p>
<p>For more details on historical changes, refer to:</p> <pre>/usr/share/doc/atf/NEWS.md</pre> <h2>AUTHORS</h2>
<p>For more details on the people that made <code>ATF</code> possible, refer to:</p> <pre>/usr/share/doc/atf/AUTHORS</pre>
