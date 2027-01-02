---
title: "App::perlimports::Document(3)"
name: "app-perlimports-document"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-perlimports-document/"
description: "App::perlimports::Document – Make implicit imports explicit"
---

<p>App::perlimports::Document – Make implicit imports explicit</p> <h2>VERSION</h2>
<p>version 0.000060</p> <h2>MOTIVATION</h2>
<p>This module is to be used internally by perlimports. It shouldn't be relied upon by anything else.</p> <h3>inspector_for( $module_name )</h3>
<p>Returns an App::perlimports::ExporterInspector object for the given module.</p> <h3>linter_success</h3>
<p>Returns true if document was linted without errors, otherwise false.</p> <h3>tidied_document</h3>
<p>Returns a serialized PPI document with (hopefully) tidy import statements.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>constants</dt> 
<dd>Hashref catalog of detected constants in the document. So the line:  <pre> use constant FIRST_IDX =&gt; 0;
    </pre> <p>results in a corresponding entry in the constants hashref:</p>  <pre> FIRST_IDX =&gt; {
   name        =&gt; 'FIRST_IDX', # (plain string)
   token       =&gt; 'FIRST_IDX', # (PPI::Token::Word usually)
   definition  =&gt; [ PPI::Token.. ],
   end         =&gt; { line =&gt; 9, column =&gt; 32 },
 },
    </pre> <p>The &quot;end&quot; is the (line, character) position of the last character of the constant import statement. This might be useful since the constant is only defined (at compile time!) after this statement. (Note: locations can become stale!)</p> <p>The &quot;name&quot; field is useful when the constant was defined using atypical syntax (no fat arrow), since the token doesn't stringify the same:</p>  <pre> use constant 'FIRST_IDX', 0;
 # token eq &quot;'FIRST_IDX'&quot;, # (PPI::Token::Quote::Single)
 # name  eq 'FIRST_IDX',   # same as $token-&gt;string
    </pre> </dd> 
<dt>includes</dt> 
<dd>An arrayref of PPI::Statement::Include statements found in the document, excluding pragmas, ignored modules, and 'use VERSION' statements.</dd> 
<dt>found_imports</dt> 
<dd>A hashref catalog of symbols imported from each package by a use statement, e.g.  <pre>  { Carp =&gt; ['croak', ..], ... }
    </pre> <p>In lint mode, this attribute is never altered.</p> <p>In edit mode, when tidied_document is called, with each include that gets processed, this list gets updated to what we think it should be. We do this so that we can keep track of what previous modules are really importing, to avoid duplicate imports (same symbol name from different packages).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Olaf Alders &lt;olaf@wundercounter.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
