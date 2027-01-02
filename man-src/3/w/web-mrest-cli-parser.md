---
title: "Web::MREST::CLI::Parser(3)"
name: "web-mrest-cli-parser"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-cli-parser/"
description: "Web::MREST::CLI::Parser – Parser for demo MREST command line client"
---

<p>Web::MREST::CLI::Parser – Parser for demo MREST command line client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Try::Tiny;
    
    my $status;
    my @tokens = split /\s+/, 'MY SAMPLE COMMAND';
    try { 
        Web::MREST::CLI::Parse::parse_tokens( [], \@tokens ); 
    } catch { 
        $status = $_; 
    };</code></pre><h2>CLI COMMANDS</h2>
<p>The parsing of CLI commands takes place in the &quot;parse_tokens&quot; function, which calls itself recursively until it gets to a rather macabre-sounding</p>

<pre>    die send_req . . .
</pre>
<p>This causes control to return to the while loop in &quot;bin/mrest-cli&quot; with the return value of the &quot;send_req&quot;, which is a status object.</p>
<p>All tokens should be chosen to be distinguishable by their first three characters.</p>
