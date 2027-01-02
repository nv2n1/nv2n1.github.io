---
title: "GO::IO::ObanOwl(3)"
name: "go-io-obanowl"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-io-obanowl/"
description: "GO::IO::ObanOwl – Utility class to dump GO terms as xml."
---

<pre>  GO::IO::ObanOwl - dump GO terms as xml
</pre> <h2>SYNOPSIS</h2>
<pre><code>    my $apph = GO::AppHandle-&gt;connect(-d=&gt;$go, -dbhost=&gt;$dbhost);
    my $term = $apph-&gt;get_term({acc=&gt;00003677});
    #### "&gt;-" is STDOUT
    my $out = new FileHandle("&gt;-");  
    
    my $xml_out = GO::IO::XML-&gt;new(-output=&gt;$out);
    $xml_out-&gt;start_document();
    $xml_out-&gt;draw_term($term);
    $xml_out-&gt;end_document();</code></pre><p>OR:</p><pre><code>    my $apph = GO::AppHandle-&gt;connect(-d=&gt;$go, -dbhost=&gt;$dbhost);
    my $term = $apph-&gt;get_node_graph(-acc=&gt;00003677, -depth=&gt;2);
    my $out = new FileHandle("&gt;-");  
    
    my $xml_out = GO::IO::XML(-output=&gt;$out);
    $xml_out-&gt;start_document();
    $xml_out-&gt;draw_node_graph($term, 3677);
    $xml_out-&gt;end_document();</code></pre><h2>DESCRIPTION</h2>
<p>Utility class to dump GO terms as xml. Currently you just call start_ducument, then draw_term for each term, then end_document.</p>
<p>If there's a need I'll add draw_node_graph, draw_node_list, etc.</p> <h3>new</h3>
<pre>    Usage   - my $xml_out = GO::IO::XML-&gt;new(-output=&gt;$out);
    Returns - None
    Args    - Output FileHandle
</pre>
<p>Initializes the writer object. To write to standard out, do:</p>
<p>my $out = new FileHandle(&quot;&gt;-&quot;); my $xml_out = new GO::IO::XML(-output=&gt;$out);</p> <h3>xml_header</h3>
<pre>    Usage   - $xml_out-&gt;xml_header;
    Returns - None
    Args    - None
</pre>
<p>start_document prints the &quot;Content-type: text/xml&quot; statement. If creating a cgi script, you should call this before start_document.</p> <h3>start_document</h3>
<pre>    Usage   - $xml_out-&gt;start_document(-timestamp=&gt;$time);
    Returns - None
    Args    - optional: timestamp string, pre-formatted
</pre>
<p>start_ducument takes care of the fiddly bits like xml declarations, namespaces, etc. It draws the initial tags and leaves the document ready to add go:term nodes.</p> <h3>end_document</h3>
<pre>    Usage   - $xml_out-&gt;end_document();
</pre>
<p>Call this when done.</p> <h3>draw_node_graph</h3>
<pre>    Usage   - $xml_out-&gt;draw_node_graph(-graph=&gt;$graph);
    Returns - None
    Args    -graph=&gt;$node_graph, 
            -focus=&gt;$acc,                      ## optional
            -show_associations=&gt;&quot;yes&quot; or &quot;no&quot;  ## optional
</pre> <h3>draw_term</h3>
<pre>    Usage   - $xml_out-&gt;draw_term();
    Returns - None
    Args    -term=&gt;$term, 
            -graph=&gt;$graph, 
            -is_focus=&gt;&quot;yes&quot; or &quot;no&quot;,    ## optional
            -show_associations=&gt;&quot;yes&quot; or &quot;no&quot;,    ## optional
            -show_terms=&gt;&quot;yes&quot; or &quot;no&quot;,    ## optional, just draws associations
</pre> <h3></h3>
<p>sub characters</p>

<pre>  This is simply a wrapper to XML::Writer-&gt;characters
  which strips out any non-ascii characters.
</pre> <h3></h3>
<p>sub dataElement</p>

<pre>  This is simply a wrapper to XML::Writer-&gt;dataElement
  which strips out any non-ascii characters.
</pre>
