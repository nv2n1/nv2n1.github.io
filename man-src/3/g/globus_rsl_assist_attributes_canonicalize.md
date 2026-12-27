---

title: "globus_rsl_assist_attributes_canonicalize(3)"
name: "globus_rsl_assist_attributes_canonicalize"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_rsl_assist_attributes_canonicalize/"
description: "globus_rsl_assist – RSL Helper Functions"
---

<p>globus_rsl_assist – RSL Helper Functions</p>
<p> <br/> - RSL Helper Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_rsl_assist_attributes_canonicalize (globus_rsl_t *rsl) Canonicalize all attribute names in an RSL parse tree. void globus_rsl_assist_string_canonicalize (char *ptr) Canonicalize an attribute name.</p><h2>Detailed Description</h2>
<p>RSL Helper Functions.</p>
<p>The rsl_assist library provide a set of functions to canonicalize RSL parse trees or strings.</p> <h2>Function Documentation</h2> <h3>int globus_rsl_assist_attributes_canonicalize (globus_rsl_t * rsl)</h3>
<p>Canonicalize all attribute names in an RSL parse tree. The <b>globus_rsl_assist_attributes_canonicalize()</b> function performs an in-place canonicalization of the RSL parse tree pointed to by its <i>rsl</i> parameter. All relation attribute names will be changed so that they lower-case, with all internal underscore characters removed.</p>

<p><b>Parameters</b></p>
<p><i>rsl</i> Pointer to the RSL parse tree to canonicalize.</p>
<p><b>Returns</b></p>
<p>If <b>globus_rsl_assist_attributes_canonicalize()</b> is successful, it will ensure that all attribute names in the given RSL will be in canonical form and return GLOBUS_SUCCESS. If an error occurs, it will return GLOBUS_FAILURE.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_FAILURE</i> Failure</p> <h3>void globus_rsl_assist_string_canonicalize (char * ptr)</h3>
<p>Canonicalize an attribute name. The <b>globus_rsl_assist_string_canonicalize()</b> function modifies the NULL-terminated string pointed to by its <i>ptr</i> parameter so that it is in canonical form. The canonical form is all lower-case with all underscore characters removed.</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> Pointer to the RSL string to modify in place.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_rsl from the source code.</p>
