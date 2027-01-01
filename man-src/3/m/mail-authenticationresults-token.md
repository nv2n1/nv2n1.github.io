---
title: "Mail::AuthenticationResults::Token(3)"
name: "mail-authenticationresults-token"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-token/"
description: "Mail::AuthenticationResults::Token – Base class for modelling AuthenticationResults Header parts"
---

<p>Mail::AuthenticationResults::Token – Base class for modelling AuthenticationResults Header parts</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>Classes representing a tokenised Authentication Results Header, used in parsing</p> <h2>METHODS</h2> <h3>new( $header, $args )</h3>
<p>Return a new Token object parsed from the given $header string using $args</p>
<p>$args value depend on the subclass of Token used, possible types are</p>
<p>Mail::AuthenticationResults::Token::Assignment an assignment operator Mail::AuthenticationResults::Token::Comment a comment Mail::AuthenticationResults::Token::QuotedString a quoted string Mail::AuthenticationResults::Token::Separator a separator Mail::AuthenticationResults::Token::String a string</p> <h3>new_from_value( $value )</h3>
<p>Create a new token from the given value</p> <h3><b>value()</b></h3>
<p>Return the value of the current Token instance.</p> <h3><b>remainder()</b></h3>
<p>Return the remainder of the header string after parsing the current token out.</p> <h3><b>parse()</b></h3>
<p>Run the parser on the current $header and set up <b>value()</b> and <b>remainder()</b>.</p> <h3><b>is()</b></h3>
<p>Return the type of token we are.</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
