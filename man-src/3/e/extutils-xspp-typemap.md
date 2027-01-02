---
title: "ExtUtils::XSpp::Typemap(3)"
name: "extutils-xspp-typemap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-typemap/"
description: "ExtUtils::XSpp::Typemap – map types"
---

<p>ExtUtils::XSpp::Typemap – map types</p> <h2>METHODS</h2> <h3>ExtUtils::XSpp::Typemap::type</h3>
<p>Returns the ExtUtils::XSpp::Node::Type that is used for this typemap.</p> <h3><b>ExtUtils::XSpp::Typemap::xs_type()</b></h3>
<p>(Optional) XS typemap identifier (e.g. T_IV) for this C++ type.</p> <h3><b>ExtUtils::XSpp::Typemap::xs_input_code()</b></h3>
<p>(Optional) XS input code for the associated XS typemap.</p> <h3><b>ExtUtils::XSpp::Typemap::xs_output_code()</b></h3>
<p>(Optional) XS output code for the associated XS typemap.</p> <h3><b>ExtUtils::XSpp::Typemap::cpp_type()</b></h3>
<p>Returns the C++ type to be used for the local variable declaration.</p> <h3>ExtUtils::XSpp::Typemap::input_code( perl_argument_name, cpp_var_name1, ... )</h3>
<p>Code to put the contents of the perl_argument (typically ST(x)) into the C++ variable(s).</p> <h3>ExtUtils::XSpp::Typemap::output_code( perl_variable, c_variable )</h3> <h3>ExtUtils::XSpp::Typemap::cleanup_code( perl_variable, c_variable )</h3> <h3>ExtUtils::XSpp::Typemap::call_parameter_code( parameter_name )</h3> <h3>ExtUtils::XSpp::Typemap::call_function_code( function_call_code, return_variable )</h3>
<p>Allows modifying the code used in the function/method call. The first parameter has the form &quot;THIS-&quot;method( &lt;args&gt; )&gt;, the second parameter is a variable to hold the return value.</p>
