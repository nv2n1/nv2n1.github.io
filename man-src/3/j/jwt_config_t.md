---
title: "jwt_config_t(3)"
name: "jwt_config_t"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_config_t/"
description: "jwt_config_t – Structure used to pass state with a user callback."
---

<p>jwt_config_t – Structure used to pass state with a user callback.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Fields</h3><p>const jwk_item_t * key jwt_alg_t alg void * ctx</p><h2>Detailed Description</h2>
<p>Structure used to pass state with a user callback.</p> <h2>Field Documentation</h2> <h3><b>jwt_alg_t</b> jwt_config_t::alg</h3>
<p>For algorithm matching</p> <h3>void* jwt_config_t::ctx</h3>
<p>User controlled context</p> <h3>const <b>jwk_item_t</b>* jwt_config_t::key</h3>
<p>A JWK to use for key</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
