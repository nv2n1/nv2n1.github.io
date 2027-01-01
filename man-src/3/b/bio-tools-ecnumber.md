---
title: "Bio::Tools::ECnumber(3)"
name: "bio-tools-ecnumber"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-ecnumber/"
description: "Bio::Tools::ECnumber – representation of EC numbers (Enzyme Classification)"
---

<p>Bio::Tools::ECnumber – representation of EC numbers (Enzyme Classification)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::ECnumber;
  # Creation of ECnumber objects
  my $EC1 = Bio::Tools::ECnumber-&gt;new( -ec_string =&gt; "4.3.2.1" );
  my $EC2 = Bio::Tools::ECnumber-&gt;new( -ec_string =&gt; "EC 1.1.1.1" );
  my $EC3 = Bio::Tools::ECnumber-&gt;new();
  # Copying
  my $EC4 = $EC1-&gt;copy();
  # Modification/canonicalization of ECnumber objects
  print $EC3-&gt;EC_string( "1.01.01.001" ); # Prints "1.1.1.1".
  # Stringify
  print $EC3-&gt;EC_string();
  # or
  print $EC3-&gt;to_string();
  # Test for equality
  # -- Against ECnumber object:
  if ( $EC3-&gt;is_equal( $EC2 ) ) { # Prints "equal".
      print "equal";
  }
  # -- Against string representation of EC number:
  if ( ! $EC3-&gt;is_equal( "1.1.1.-" ) ) { # Prints "not equal".
      print "not equal";
  }
  # Test for membership
  my $EC5 = Bio::Tools::ECnumber-&gt;new( -ec_string =&gt; "4.3.2.-" ); 
  # -- Against ECnumber object.
  if ( $EC1-&gt;is_member( $EC5 ) ) { # Prints "member".
      print "member"; 
  }
  # -- Against string representation of EC number.
  if ( ! $EC1-&gt;is_member( "4.3.1.-" ) ) { # Prints "not member".
      print "not member";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Tools::ECnumber is a representation of EC numbers, the numerical hierarchy for Enzyme Classification.</p>
<p>See &lt;http://www.chem.qmul.ac.uk/iubmb/enzyme/&gt; for more details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Christian M. Zmasek</p>
<p>Email: czmasek-at-burnham.org or cmzmasek@yahoo.com</p>
<p>WWW: http://monochrome-effect.net/</p>
<p>Address:</p>

<pre>  Genomics Institute of the Novartis Research Foundation
  10675 John Jay Hopkins Drive
  San Diego, CA 92121
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $EC1 = Bio::Tools::ECnumber-&gt;new( -ec_string =&gt; &quot;4.3.2.1&quot; );
           or
           $EC2 = Bio::Tools::ECnumber-&gt;new( -ec_string =&gt; &quot;4.3.2.2&quot;,
                                             -comment   =&gt; &quot;Is EC 4.3.2.2&quot; );
           or                      
           $EC3 = Bio::Tools::ECnumber-&gt;new(); # EC3 is now &quot;-.-.-.-&quot;                      
 Function: Creates a new ECnumber object.
           Parses a EC number from &quot;x.x.x.x&quot;, &quot;EC x.x.x.x&quot;,
           &quot;ECx.x.x.x&quot;, or &quot;EC:x.x.x.x&quot;;
           x being either a positive integer or a &quot;-&quot;.
 Returns : A new ECnumber object.
 Args    : A string representing a EC number, e.g. &quot;4.3.2.1&quot;
           or &quot;EC 4.3.2.1&quot; or &quot;1.-.-.-&quot;.
</pre> <h3>init</h3>
<pre> Title   : init()
 Usage   : $EC1-&gt;init(); # EC1 is now &quot;-.-.-.-&quot;    
 Function: Initializes this ECnumber to default values.
 Returns : 
 Args    :
</pre> <h3>copy</h3>
<pre> Title   : copy()
 Usage   : $EC2 = $EC1-&gt;copy();
 Function: Creates a new ECnumber object which is an exact copy
           of this ECnumber.
 Returns : A copy of this ECnumber.
 Args    :
</pre> <h3>EC_string</h3>
<pre> Title   : EC_string
 Usage   : $EC3-&gt;EC_string( &quot;1.1.1.-&quot; );
           or
           print $EC3-&gt;EC_string();
 Function: Set/get for string representations of EC numbers.
           Parses a EC number from &quot;x.x.x.x&quot;, &quot;EC x.x.x.x&quot;,
           &quot;ECx.x.x.x&quot;, or &quot;EC:x.x.x.x&quot;;
           x being either a positive integer or a &quot;-&quot;.
 Returns : A string representations of a EC number.
 Args    : A string representations of a EC number.
</pre> <h3>to_string</h3>
<pre> Title   : to_string()
 Usage   : print $EC3-&gt;to_string();
 Function: To string method for EC numbers
           (equals the &quot;get&quot; functionality of &quot;EC_string&quot;).
 Returns : A string representations of a EC number.
 Args    :
</pre> <h3>is_equal</h3>
<pre> Title   : is_equal
 Usage   : if ( $EC3-&gt;is_equal( $EC2 ) )
           or
           if ( $EC3-&gt;is_equal( &quot;1.1.1.-&quot; ) )
 Function: Checks whether this ECnumber is equal to the argument
           EC number (please note: &quot;1.1.1.1&quot; != &quot;1.1.1.-&quot;).
 Returns : True (1) or false (0).
 Args    : A ECnumber object or a string representation of a EC number.
</pre> <h3>is_member</h3>
<pre> Title   : is_member
 Usage   : if ( $EC1-&gt;is_member( $EC5 ) )
           or
           if ( $EC1-&gt;is_member( &quot;4.3.-.-&quot; ) )
 Function: Checks whether this ECnumber is a member of the (incomplete)
           argument EC number (e.g. &quot;1.1.1.1&quot; is a member of &quot;1.1.1.-&quot;
           but not of &quot;1.1.1.2&quot;).
 Returns : True (1) or false (0).
 Args    : A ECnumber object or a string representation of a EC number.
</pre> <h3>enzyme_class</h3>
<pre> Title   : enzyme_class
 Usage   : $EC1-&gt;enzyme_class( 1 );
           or 
           print $EC1-&gt;enzyme_class(); 
 Function: Set/get for the enzyme class number of ECnumbers.
 Returns : The enzyme class number of this ECnumber.
 Args    : A positive integer or &quot;-&quot;.
</pre> <h3>sub_class</h3>
<pre> Title   : sub_class
 Usage   : $EC1-&gt;sub_class( 4 );
           or 
           print $EC1-&gt;sub_class(); 
 Function: Set/get for the enzyme sub class number of ECnumbers.
 Returns : The enzyme sub class number of this ECnumber.
 Args    : A positive integer or &quot;-&quot;.
</pre> <h3>sub_sub_class</h3>
<pre> Title   : sub_sub_class
 Usage   : $EC1-&gt;sub_sub_class( 12 );
           or 
           print $EC1-&gt;sub_sub_class(); 
 Function: Set/get for the enzyme sub sub class number of ECnumbers.
 Returns : The enzyme sub sub class number of this ECnumber.
 Args    : A positive integer or &quot;-&quot;.
</pre> <h3>serial_number</h3>
<pre> Title   : serial_number
 Usage   : $EC1-&gt;serial_number( 482 );
           or 
           print $EC1-&gt;serial_number(); 
 Function: Set/get for the serial number of ECnumbers.
 Returns : The serial number of this ECnumber.
 Args    : A positive integer or &quot;-&quot;.
</pre> <h3>comment</h3>
<pre> Title   : comment
 Usage   : $EC1-&gt;comment( &quot;deprecated&quot; );
           or 
           print $EC1-&gt;comment();
 Function: Set/get for a arbitrary comment.
 Returns : A comment [scalar].
 Args    : A comment [scalar].
</pre>
