---
title: "X12::Parser(3)"
name: "x12-parser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x12-parser/"
description: "X12::Parser – Perl module for parsing X12 Transaction files"
---

<p>X12::Parser – Perl module for parsing X12 Transaction files</p> <h2>SYNOPSIS</h2>
<pre><code>    use X12::Parser;
    # Create a parser object
    my $p = new X12::Parser;
    # Parse a file with the transaction specific configuration file
    $p-&gt;parsefile ( 
        file =&gt; '837.txt',
        conf =&gt; 'X12-837P.cf' 
    );
    # Step through the file 
    while ( my $loop = $p-&gt;get_next_loop ) {
        my @loop = $p-&gt;get_loop_segments; 
    }
    # or use this method instead 
    while ( my ($pos, $loop) = $p-&gt;get_next_pos_loop ) { 
        my @loop = $p-&gt;get_loop_segments; 
    }
    # or use
    while ( my ($pos, $level, $loop) = $p-&gt;get_next_pos_level_loop ) {
        my @loop = $p-&gt;get_loop_segments; 
    }</code></pre><h2>ABSTRACT</h2>
<p>X12::Parser package provides a efficient way to parse X12 transaction files. Although this package is built keeping HIPAA related X12 transactions in mind, it is flexible and can be adapted to parse any X12 or similar transactions.</p> <h2>DESCRIPTION</h2>
<p>The X12::Parser is a token based parser for parsing X12 transaction files. The parsing of transaction files requires the presence of configuration files for the different transaction types.</p>
<p>The following methods are available:</p>
<dl> 
<dt>new</dt> 
<dd> <pre>    $p = new X12::Parser;
    </pre> <p>This is the object constructor method. It does not take any arguments. It only initializes the members variables required for parsing the transaction file.</p> </dd> 
<dt>parsefile</dt> 
<dd> <pre>    $p-&gt;parsefile(file =&gt; '837.txt', conf =&gt; 'X12-837P.cf');
    </pre> <p>This method takes two arguments. The first argument is the transaction file that needs to be parsed. The second argument specifies the configuration file to be used for parsing the transaction file.</p> <p>To create your own configuration file read the X12::Parser::Readme man page.</p> </dd> 
<dt>parse</dt> 
<dd> <pre>    open($file, '837.txt');
    $p-&gt;parse(handle =&gt; $file, conf =&gt; 'X12-837P.cf');
    </pre> <p>This method is similar to parsefile, except it takes an open file handle as input.</p> </dd> 
<dt>closefile</dt> 
<dd> <pre>    $p-&gt;closefile();
    </pre> <p>Close a X12 file. If you parse an X12 file till the very end the Parser will close the file. But if you only parse a few segments you can explicitly close the file by calling <b>closefile()</b>;</p> </dd> 
<dt>get_next_loop</dt> 
<dd> <pre>    $p-&gt;get_next_loop;
    </pre> <p>This function returns the name of the next loop that is present in the file being parsed. The loop name is as specified in the cf file.</p> </dd> 
<dt>get_loop_segments</dt> 
<dd> <pre>    $p-&gt;get_loop_segments;
    </pre> <p>This function returns the segments in the loop that was returned by <b>get_next_loop()</b>. This function is to be used in tandem with the get_next_loop. If not it may return/produce undesired results.</p> </dd> 
<dt>get_next_pos_loop</dt> 
<dd> <pre>    $p-&gt;get_next_pos_loop;
    </pre> <p>This function returns the next loop name and the segment position. Note position 1 corresponds to the first segment.</p> </dd> 
<dt>get_next_pos_level_loop</dt> 
<dd> <pre>    $p-&gt;get_next_pos_level_loop;
    </pre> <p>Same as <b>get_next_pos_loop()</b> except that in addition this function returns the level of the loop. The level corresponds to the level of the loop in the loop hierarchy. The top level loop has level 1.</p> </dd> 
<dt>print_tree</dt> 
<dd> <pre>    $p-&gt;print_tree;
    </pre> <p>Prints the transaction file in a tree format.</p> </dd> 
<dt>get_segment_separator</dt> 
<dd> <pre>    $p-&gt;get_segment_separator;
    </pre> <p>Get the segment separator.</p> </dd> 
<dt>get_element_separator</dt> 
<dd> <pre>    $p-&gt;get_element_separator;
    </pre> <p>Get the element separator.</p> </dd> 
<dt>get_subelement_separator</dt> 
<dd> <pre>    $p-&gt;get_subelement_separator;
    </pre> <p>Get the sub-element separator.</p> </dd>
</dl>
<p>The configuration files provided with this package and the corresponding transaction type are mentioned below. These are the X12 HIPAA transactions.</p>

<pre>            type    configuration file
            ----    ------------------
        1)   270    270_004010X092.cf
        2)   271    271_004010X092.cf
        3)   276    276_004010X093.cf
        4)   277    277_004010X092.cf
        5)   278    278_004010X094_Req.cf
        6)   278    278_004010X094_Res.cf
        7)   820    820_004010X061.cf
        8)   834    834_004010X095.cf
        9)   835    835_004010X091.cf
        10)  837I   837_004010X096.cf
        11)  837D   837_004010X097.cf
        12)  837P   837_004010X098.cf
</pre>
<p>These cf files are installed in under the X12/Parser/cf folder.</p>
<p>The sample cf files provided with this package are good to the best of the authors knowledge. However the user should ensure the validity of these files. The user may use them as is at their own risk.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>For details on Transaction sets refer to: National Electronic Data Interchange Transaction Set Implementation Guide. Implementation guides are available for all the Transaction sets.</p>
<p>X12::Parser::Readme for more information on the Parser and configuration files.</p>
<p>X12::Parser::Tree</p>
<p>X12::Parser::Cf</p>
<p>If you have a mailing list set up for your module, mention it here.</p>
<p>If you have a web site set up for your module, mention it here.</p> <h2>AUTHOR</h2>
<p>Prasad Balan, <i>prasad@cpan.org</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Prasad Balan</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
