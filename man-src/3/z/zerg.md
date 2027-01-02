---
title: "Zerg(3)"
name: "zerg"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zerg/"
description: "Zerg – a lexical scanner for BLAST reports."
---

<p>Zerg – a lexical scanner for BLAST reports.</p> <h2>SYNOPSIS</h2>
<pre><code>use Zerg;</code></pre><h2>DESCRIPTION</h2>
<p>This manpage describes the Zerg library and its interface for use with Perl.</p>
<p>The Zerg library contains a C/flex lexical scanner for BLAST reports and a set of supporting functions. It is centered on a &quot;get_token&quot; function that scans the input for specified lexical elements and, when one is found, returns its code and value to the user.</p>
<p>It is intended to be fast: for that we used flex, which provides simple regular expression matching and input buffering in the generated C scanner. And it is intended to be simple in the sense of providing just a lexical scanner, with no features whose support could slow down its main function.</p> <h3>FUNCTIONS</h3>
<p><b>zerg_get_token()</b> is the core function of this module. Each time it is called, it scans the input BLAST report for the next &quot;interesting&quot; lexical element and returns its code and value. Codes are listed in the section &quot;EXPORTED CONSTANTS (TOKEN CODES)&quot;. Code zero (not listed) means end of file.</p>

<pre>  ($code, $value) = Zerg::zerg_get_token();
</pre>
<p>zerg_open_file($filename) opens $filename in read-only mode and set it as the input to the scanner. If this function is not called, the standard input is used.</p>

<pre>  Zerg::zerg_open_file($filename);
</pre>
<p><b>zerg_close_file()</b> closes the file opened with <b>zerg_open_file()</b>.</p>
<p><b>zerg_get_token_offset()</b> returns the byte offset (relative to the beginning of file) of the last token read. (See section BUGS).</p>
<p>zerg_ignore($code) instructs zerg_get_token not to return when it finds a token with code $code.</p>
<p><b>zerg_ignore_all()</b> does zerg_ignore on all token codes.</p>
<p>zerg_unignore($code) instructs zerg_get_token to return when it finds a token with code $code.</p>
<p><b>zerg_unignore_all()</b> does zerg_unignore on all token codes.</p>

<pre>  Example:
  Zerg::zerg_ignore_all();
  Zerg::zerg_unignore(QUERY_NAME);
  Zerg::zerg_unignore(SUBJECT_NAME);
</pre> <h3>EXPORTED CONSTANTS (TOKEN CODES)</h3>
<pre>    ALIGNMENT_LENGTH    
    BLAST_VERSION               
    CONVERGED           
    DATABASE            
    DESCRIPTION_ANNOTATION      
    DESCRIPTION_EVALUE  
    DESCRIPTION_HITNAME         
    DESCRIPTION_SCORE   
    END_OF_REPORT               
    EVALUE                      
    GAPS                        
    HSP_METHOD          
    IDENTITIES          
    NOHITS                      
    PERCENT_IDENTITIES  
    PERCENT_POSITIVES   
    POSITIVES           
    QUERY_ALI           
    QUERY_ANNOTATION    
    QUERY_END           
    QUERY_FRAME                 
    QUERY_LENGTH                
    QUERY_NAME          
    QUERY_ORIENTATION   
    QUERY_START                 
    REFERENCE           
    ROUND_NUMBER                
    ROUND_SEQ_FOUND     
    ROUND_SEQ_NEW               
    SCORE                       
    SCORE_BITS          
    SEARCHING           
    SUBJECT_ALI                 
    SUBJECT_ANNOTATION  
    SUBJECT_END                 
    SUBJECT_FRAME               
    SUBJECT_LENGTH              
    SUBJECT_NAME                
    SUBJECT_ORIENTATION         
    SUBJECT_START               
    TAIL_OF_REPORT              
    UNMATCHED
</pre> <h3>NOTES ON THE SCANNER</h3>
<p>Some BLAST parsers rely on some simple regular expression matches to conclude about token types and values. For example: an input line matching /^Query=\s(\S+)/ should make such a &quot;loose&quot; parser to infer that a token was found, it is a query name and its value is $1. Although improbable, it is perfectly possible for an anotation field to match /^Query=\s(\S+)/. Worse than this is the fact that those parsers are often unable to detect corrupt or truncated BLAST reports, possibly producing inaccurate information.</p>
<p>The scanner provided by this library is much more stringent: for a token to match it must be in its place in the context of a BLAST report. For example: in a single BLAST report, a QUERY_NAME cannot follow another QUERY_NAME. The scanner can be thought as, and in fact it is, a big regular expression that matches an entire BLAST report.</p>
<p>A special token code (UNMATCHED) is provided for cases in which the input text does not match any other lexical rule of the scanner. When an umnacthed character is found, either the report is corrupt or the scanner has a bug.</p>
<p>If you are interested in only a few token codes, try to <b>zerg_ignore()</b> as much codes you can. This will avoid unnecessary function calls that eat a lot of CPU.</p> <h2>EXAMPLES</h2>
<p>This program prints the code and the value of each token it finds.</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Zerg;
  my ($code, $value);
  while((($code, $value)= Zerg::zerg_get_token()) &amp;&amp; $code)
  {
      print &quot;$code\t$value\n&quot;;
  }
</pre>
<p>The program below is a &quot;syntax checker&quot;. The presence of UNMATCHEDs is a strong indicator of problems in the BLAST report. (See section NOTES ON THE SCANNER)</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Zerg;
  my ($code, $value);
  Zerg::zerg_ignore_all();
  Zerg::zerg_unignore(UNMATCHED);
  while((($code, $value)= Zerg::zerg_get_token()) &amp;&amp; $code)
  {
      print &quot;UNMATCHED CHAR:\t$value\n&quot;;
  }
</pre> <h2>BUGS</h2>
<p>The tokens DESCRIPTION_ANNOTATION, DESCRIPTION_SCORE and DESCRIPTION_EVALUE are scanned all at once and released one by one on user request. So, if the user wants to get any of these fields, they must be unignored BEFORE scanning DESCRIPTION_ANNOTATION.</p>
<p><b>zerg_get_token_offset()</b> may return incorrect values for these tokens and those that are modified by the parser, namely: QUERY_LENGTH, SUBJECT_LENGTH, EVALUE, GAPS.</p> <h2>TODO</h2>
<p>Add more tokens to the scanner as the need for that appears.</p> <h2>AUTHOR</h2>
<p>Apuã Paquola, IQ-USP Bioinformatics Lab, apua@iq.usp.br</p>
<p>Laszlo Kajan &lt;lkajan@rostlab.org&gt;, Technical University of Munich, Germany</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-flex/">flex</a></b>(1), http://www.bioperl.org, http://www.ncbi.nlm.nih.gov/BLAST</p>
