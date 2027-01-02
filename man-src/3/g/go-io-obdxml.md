---
title: "GO::IO::OBDXML(3)"
name: "go-io-obdxml"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-io-obdxml/"
description: "GO::IO::OBDXML – Utility class to dump GO terms as OBD XML."
---

<pre>  GO::IO::OBDXML - dump GO terms as xml
</pre> <h2>SYNOPSIS</h2>
<pre><code>    my $apph = GO::AppHandle-&gt;connect(-d=&gt;$go, -dbhost=&gt;$dbhost);
    my $term = $apph-&gt;get_term({acc=&gt;00003677});
    #### "&gt;-" is STDOUT
    my $out = new FileHandle("&gt;-");
    my $xml_out = GO::IO::OBDXML-&gt;new(-output=&gt;$out);
    $xml_out-&gt;start_document();
    $xml_out-&gt;draw_term($term);
    $xml_out-&gt;end_document();</code></pre><p>OR:</p><pre><code>    my $apph = GO::AppHandle-&gt;connect(-d=&gt;$go, -dbhost=&gt;$dbhost);
    my $term = $apph-&gt;get_node_graph(-acc=&gt;00003677, -depth=&gt;2);
    my $out = new FileHandle("&gt;-");
    my $xml_out = GO::IO::OBDXML(-output=&gt;$out);
    $xml_out-&gt;start_document();
    $xml_out-&gt;draw_graph($term, 3677);
    $xml_out-&gt;end_document();</code></pre><h2>DESCRIPTION</h2>
<p>Utility class to dump GO terms as OBD XML. Currently you just call start_ducument, then draw_term for each term, then end_document.</p> <h3>new</h3>
<pre>    Usage   - my $xml_out = GO::IO::OBDXML-&gt;new(-output=&gt;$out);
    Returns - None
    Args    - Output FileHandle
</pre>
<p>Initializes the writer object. To write to standard out, do:</p>
<p>my $out = new FileHandle(&quot;&gt;-&quot;); my $xml_out = new GO::IO::OBDXML(-output=&gt;$out);</p> <h3>cgi_header</h3>
<pre>    Usage   - $xml_out-&gt;cgi_header;
    Returns - None
    Args    - None
</pre>
<p>cgi_header prints the &quot;Content-type: text/xml&quot; statement. If creating a CGI script, you should call this before start_document.</p> <h3>start_document</h3>
<pre>    Usage   - $xml_out-&gt;start_document;
    Returns - None
    Args    - None
</pre>
<p>start_document takes care of the fiddly bits like xml declarations, namespaces, etc. It draws the initial tags and leaves the document ready to add go:term nodes.</p> <h3>start_graph</h3>
<pre>    Usage   - $xml_out-&gt;start_graph;
    Returns - None
    Args    - None
</pre>
<p>start_graph opens a new graph segment.</p> <h3>end_document</h3>
<pre>    Usage   - $xml_out-&gt;end_document;
</pre>
<p>Call this when done.</p> <h3>end_graph</h3>
<pre>    Usage   - $xml_out-&gt;end_graph;
</pre>
<p>Call this when done a graph segment.</p> <h3>draw_node_graph</h3>
<pre>    Usage   - $xml_out-&gt;draw_node_graph(-graph=&gt;$graph);
    Returns - None
    Args    -graph=&gt;$graph,
            -show_associations=&gt;'yes' or 'no', # optional, default 'yes'.
            -show_terms=&gt;'yes' or 'no',        # optional, default 'yes'.
            -show_xrefs=&gt;'yes' or 'no',        # optional, default 'yes'.
            -show_evidence=&gt;'yes' or 'no',     # optional, default 'yes'.
</pre> <h3>draw_term</h3>
<pre>    Usage   - $xml_out-&gt;draw_term();
    Returns - None
    Args    -term=&gt;$term,
            -graph=&gt;$graph,                    # optional
            -show_associations=&gt;'yes' or 'no', # optional, default 'yes'.
            -show_terms=&gt;'yes' or 'no',        # optional, default 'yes'.
            -show_xrefs=&gt;'yes' or 'no',        # optional, default 'yes'.
            -show_evidence=&gt;'yes' or 'no',     # optional, default 'yes'.
</pre>
