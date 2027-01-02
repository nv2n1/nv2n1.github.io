---
title: "CSAF::Parser(3)"
name: "csaf-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-parser/"
description: "CSAF::Parser – Parse a CSAF document"
---

<p>CSAF::Parser – Parse a CSAF document</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Parser;
    my $parser = eval { CSAF::Parser-&gt;new(file =&gt; 'csaf-2023-01.json') };
    Carp::croak "Failed to parse CSAF document" if ($@);
    my $csaf = $parser-&gt;parse;
    $csaf-&gt;document-&gt;title('CSAF Document');
    $csaf-&gt;to_string;</code></pre><h2>DESCRIPTION</h2>
<p>CSAF document parser.</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>data</dt> 
<dd>CSAF document hash.</dd> 
<dt>file</dt> 
<dd>CSAF document file.</dd> 
<dt>content</dt> 
<dd>CSAF document string.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>new ([file =&gt; ($path | &lt;FH&gt;) | content =&gt; $json_string | data =&gt; $hash])</dt> 
<dd>CSAF document file:  <pre>    my $parser = CSAF::Parser-&gt;new(file =&gt; 'csaf-2023-01.json');
    open (my $fh, '&lt;', 'csaf-2023-01.json') or die $!;
    my $parser = CSAF::Parser-&gt;new(file =&gt; $fh);
    </pre> <p>CSAF document in JSON string format:</p>  <pre>    my $parser = CSAF::Parser-&gt;new(content =&gt; &lt;&lt;JSON);
    {
      &quot;document&quot;: {
        &quot;category&quot;: &quot;csaf_base&quot;,
        &quot;csaf_version&quot;: &quot;2.0&quot;,
        &quot;publisher&quot;: {
          &quot;category&quot;: &quot;other&quot;,
          &quot;name&quot;: &quot;OASIS CSAF TC&quot;,
          &quot;namespace&quot;: &quot;https://csaf.io&quot;
        },
        &quot;title&quot;: &quot;Template for generating CSAF files for Validator examples&quot;,
        &quot;tracking&quot;: {
          &quot;current_release_date&quot;: &quot;2021-07-21T10:00:00.000Z&quot;,
          &quot;id&quot;: &quot;OASIS_CSAF_TC-CSAF_2.0-2021-TEMPLATE&quot;,
          &quot;initial_release_date&quot;: &quot;2021-07-21T10:00:00.000Z&quot;,
          &quot;revision_history&quot;: [
            {
              &quot;date&quot;: &quot;2021-07-21T10:00:00.000Z&quot;,
              &quot;number&quot;: &quot;1&quot;,
              &quot;summary&quot;: &quot;Initial version.&quot;
            }
          ],
          &quot;status&quot;: &quot;final&quot;,
          &quot;version&quot;: &quot;1&quot;
        }
      }
    }
    JSON
    </pre> <p>CSAF document hash:</p>  <pre>    my $parser = CSAF::Parser-&gt;new(data =&gt; {
      &quot;document&quot; =&gt; {
        &quot;category&quot; =&gt; &quot;csaf_base&quot;,
        &quot;csaf_version&quot; =&gt; &quot;2.0&quot;,
        &quot;publisher&quot; =&gt; {
          &quot;category&quot; =&gt; &quot;other&quot;,
          &quot;name&quot; =&gt; &quot;OASIS CSAF TC&quot;,
          &quot;namespace&quot; =&gt; &quot;https://csaf.io&quot;
        },
        &quot;title&quot; =&gt; &quot;Template for generating CSAF files for Validator examples&quot;,
        &quot;tracking&quot; =&gt; {
          &quot;current_release_date&quot; =&gt; &quot;2021-07-21T10:00:00.000Z&quot;,
          &quot;id&quot; =&gt; &quot;OASIS_CSAF_TC-CSAF_2.0-2021-TEMPLATE&quot;,
          &quot;initial_release_date&quot; =&gt; &quot;2021-07-21T10:00:00.000Z&quot;,
          &quot;revision_history&quot; =&gt; [
            {
              &quot;date&quot; =&gt; &quot;2021-07-21T10:00:00.000Z&quot;,
              &quot;number&quot; =&gt; 1,
              &quot;summary&quot; =&gt; &quot;Initial version.&quot;
            }
          ],
          &quot;status&quot; =&gt; &quot;final&quot;,
          &quot;version&quot; =&gt; 1
        }
      }
    });
    </pre> </dd> 
<dt>parse</dt> 
<dd>Parse the provided CSAF document and return CSAF.</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-CSAF/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-CSAF&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-CSAF.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2023-2025 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
