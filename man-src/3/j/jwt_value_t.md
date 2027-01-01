---
title: "jwt_value_t(3)"
name: "jwt_value_t"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_value_t/"
description: "jwt_value_t – Data type for get and set actions for JWT headers and claims."
---

<p>jwt_value_t – Data type for get and set actions for JWT headers and claims.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Fields</h3><p>jwt_value_type_t type const char * name union { jwt_long_t int_val const char * str_val int bool_val char * json_val }; int replace int pretty jwt_value_error_t error</p><h2>Detailed Description</h2>
<p>Data type for get and set actions for JWT headers and claims.</p>
<p>This is used for both set and get requests. Specific rules for each type is described in more detail for the set and get requests.</p>

<p><b>Note</b></p>
<p>There are helper macros to simplify setting this structure properly and reducing common mistakes. See the jwt_set_{SET,GET}_{INT,STR,BOOL,JSON} definitions.</p> <h2>Field Documentation</h2> <h3>union { ... } <b>jwt_value_t</b></h3> <h3>int jwt_value_t::bool_val</h3> <h3><b>jwt_value_error_t</b> jwt_value_t::error</h3> <h3>jwt_long_t jwt_value_t::int_val</h3> <h3>char* jwt_value_t::json_val</h3> <h3>const char* jwt_value_t::name</h3> <h3>int jwt_value_t::pretty</h3> <h3>int jwt_value_t::replace</h3> <h3>const char* jwt_value_t::str_val</h3> <h3><b>jwt_value_type_t</b> jwt_value_t::type</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
