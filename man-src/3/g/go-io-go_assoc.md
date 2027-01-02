---
title: "GO::IO::go_assoc(3)"
name: "go-io-go_assoc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-io-go_assoc/"
description: "GO::IO::go_assoc – Utility class to dump GO terms as OBD XML."
---

<pre>  GO::IO::go_assoc - dump GO terms as OBD XML
</pre> <h2>SYNOPSIS</h2>
<pre><code>    my $apph = GO::AppHandle-&gt;connect(-d=&gt;$go, -dbhost=&gt;$dbhost);
    my $term = $apph-&gt;get_term({acc=&gt;00003677});
    #### "&gt;-" is STDOUT
    my $out = new FileHandle("&gt;-");
    my $ga_out = GO::IO::go_assoc-&gt;new(-output=&gt;$out);
    $ga_out-&gt;write_term($term);</code></pre><p>OR:</p><pre><code>    my $apph = GO::AppHandle-&gt;connect(-d=&gt;$go, -dbhost=&gt;$dbhost);
    my $graph = $apph-&gt;get_node_graph(-acc=&gt;00003677, -depth=&gt;2);
    my $out = new FileHandle("&gt;-");
    my $ga_out = GO::IO::go_assoc-&gt;new(-output=&gt;$out);
    $ga_out-&gt;write_graph($graph);</code></pre><h2>DESCRIPTION</h2>
<p>Utility class to dump GO terms as OBD XML. Currently, you just call start_document, write_term for each term, then end_document.</p> <h3>new</h3>
<pre>    Usage   - my $ga_out = new GO::IO::go_assoc(-output=&gt;$out);
    Returns - Output emitter.
    Args    - Output FileHandle
</pre>
<p>Initializes the writer object. To write to standard out, do:</p>
<p>my $out = new FileHandle(&quot;&gt;-&quot;); my $ga_out = new GO::IO::go_assoc($out);</p> <h3>cgi_header</h3>
<pre>    Usage   - $ga_out-&gt;cgi_header;
    Returns - None
    Args    - None
</pre>
<p>cgi_header prints the &quot;Content-type: text/plain&quot; statement. If creating a CGI script, you should call this before further action.</p> <h3>write_graph</h3>
<pre>    Usage   - $ga_out-&gt;write_graph(-graph=&gt;$graph);
    Returns - None
    Args    -graph=&gt;$graph,
            -deep=&gt;1 or 0,           # optional, default 0.
            -qualifier=&gt;1 or 0,      # optional, default 1.
            -with=&gt;1 or 0,           # optional, default 1.
            -object_name=&gt;1 or 0,    # optional, default 1.
            -object_synonym=&gt;1 or 0, # optional, default 1.
</pre> <h3>write_term_list</h3>
<pre>    Usage   - $ga_out-&gt;write_term_list();
    Returns - None
    Args    -term_listref=&gt;$term_listref,
            -deep=&gt;1 or 0,           # optional, default 0.
            -qualifier=&gt;1 or 0,      # optional, default 1.
            -with=&gt;1 or 0,           # optional, default 1.
            -object_name=&gt;1 or 0,    # optional, default 1.
            -object_synonym=&gt;1 or 0, # optional, default 1.
</pre> <h3>write_term</h3>
<pre>    Usage   - $ga_out-&gt;write_term();
    Returns - None
    Args    -term=&gt;$term,
            -deep=&gt;1 or 0,           # optional, default 0.
            -qualifier=&gt;1 or 0,      # optional, default 1.
            -with=&gt;1 or 0,           # optional, default 1.
            -object_name=&gt;1 or 0,    # optional, default 1.
            -object_synonym=&gt;1 or 0, # optional, default 1.
</pre>
