---
title: "Object::Lazy::Validate(3)"
name: "object-lazy-validate"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-lazy-validate/"
description: "Object::Lazy::Validate – validator and initializer for Object::Lazy"
---

<p>Object::Lazy::Validate – validator and initializer for Object::Lazy</p> <h2>VERSION</h2>
<p>0.12</p> <h2>SYNOPSIS</h2>
<pre><code>    use Object::Lazy::Validate;
    my ($class, $params) = Object::Lazy::Validate::validate_new(@_);
    $params = Object::Lazy::Validate::init($params);</code></pre><h2>DESCRIPTION</h2>
<p>Validator and initializer for Object::Lazy</p> <h2>SUBROUTINES/METHODS</h2> <h3>sub validate_new</h3>
<p>Validator for the constructor of the package Object::Lazy.</p> <h3>sub init</h3>
<p>Initializer for the constructor of the package ObjectLazy.</p> <h2>DIAGNOSTICS</h2>
<p>Validator and initializer can confess at false parameters.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>nothing</p> <h2>DEPENDENCIES</h2>
<p>Params::Validate</p> <h2>INCOMPATIBILITIES</h2>
<p>not known</p> <h2>BUGS AND LIMITATIONS</h2>
<p>not known</p> <h2>AUTHOR</h2>
<p>Steffen Winkler</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007 - 2012, Steffen Winkler &quot;&lt;steffenw at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
