---
title: "CSS::DOM::PropertyParser(3)"
name: "css-dom-propertyparser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-propertyparser/"
description: "CSS::DOM::PropertyParser – Parser for CSS property values"
---

<p>CSS::DOM::PropertyParser – Parser for CSS property values</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM::PropertyParser;
  
  $spec = new CSS::DOM::PropertyParser; # empty
  # OR
  $spec = $CSS::DOM::PropertyParser::Default-&gt;clone;
  
  $spec-&gt;add_property(
   overflow =&gt; {
    format =&gt; 'visible|hidden|scroll|auto',
    default =&gt; 'visible',
    inherit =&gt; 0,
   }
  );
  
  $hashref = $spec-&gt;get_property('overflow');
  
  $hashref = $spec-&gt;delete_property('overflow');
  
  @names = $spec-&gt;property_names;</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class provide lists of supported properties for CSS::DOM style sheets. They also describe the syntax and parsing of those properties' values.</p>
<p>Some CSS properties simply have their own values (e.g., overflow); some are abbreviated forms of several other properties (e.g., font). These are referred to in this documentation as 'simple' and 'shorthand' properties.</p> <h2>CONSTRUCTOR</h2>
<p>&quot;$spec = new CSS::DOM::PropertyParser&quot; returns an object that does not recognise any properties, to which you can add your own properties.</p>
<p>There are two parser objects that come with this module. These are $CSS::DOM::PropertyParser::CSS21, which contains all of CSS 2.1, and $CSS::DOM::PropertyParser::Default, which is currently identical to the former, but to which parts of CSS 3 which eventually be added.</p>
<p>If one of the default specs will do, you don't need a constructor. Simply pass it to the CSS::DOM constructor. If you want to modify it, clone it first, using the &quot;clone&quot; method (as shown in the &quot;SYNOPSIS&quot;). It is often convenient to clone the $Default spec and delete those properties that are not supported.</p> <h2>METHODS</h2>
<dl> 
<dt>clone</dt> 
<dd>Returns a deep clone of the object. (It's deep so that you can modify the hashes/arrays inside it without modifying the original.)</dd> 
<dt>add_property ( $name, \%spec )</dt> 
<dd>Adds the specification for the named property. See &quot;HOW INDIVIDUAL PROPERTIES ARE SPECIFIED&quot;, below.</dd> 
<dt>get_property ( $name )</dt> 
<dd>Returns the hashref passed to the previous method.</dd> 
<dt>delete_property ( $name )</dt> 
<dd>Deletes the property and returns the hash ref.</dd> 
<dt>property_names</dt> 
<dd>Returns a list of the names of supported properties.</dd> 
<dt>subproperty_names ( $name )</dt> 
<dd>Returns a list of the names of $name's sub-properties if it is a shorthand property.</dd> 
<dt>match</dt> 
<dd>Currently for internal use only. See the source code for documentation. Use at your own risk.</dd>
</dl> <h2>HOW INDIVIDUAL PROPERTIES ARE SPECIFIED</h2>
<p>Before you read this the first time, look at the &quot;Example&quot; below, and then come back and use this for reference.</p>
<p>The specification for an individual property is a hash ref. There are several keys that each hash ref can have:</p>
<dl> 
<dt>format</dt> 
<dd>This is set to a string that describes the format of the property. The syntax used is based on the CSS 2.1 spec, but is not exactly the same. Unlike regular expressions, these formats are applied to properties on a token-by-token basis, not one character at a time. (This means that &quot;100|200&quot; cannot be written as &quot;[1|2]00&quot;, as that would mean &quot;1 00 | 2 00&quot;.) <p>Whitespace is ignored in the format and in the CSS property except as a token separator.</p> <p>There are several metachars (in order of precedence):</p>  <pre> [...]      grouping (like (?:...) )
 (...)      capturing group (just like a regexp)
 ?          optional
 *          zero or more
 +          one or more
 ||         alternates that can come in any order and are optional,
            but at least one must be specified  (the order will be
            retained if possible)
 |          alternates, exactly one of which is required
    </pre> <p>In addition, the following datatypes can be specified in angle brackets:</p>  <pre> &lt;angle&gt;       A number with a 'deg', 'rad' or 'grad' suffix
 &lt;attr&gt;        attr(...)
 &lt;colour&gt;      (You can omit the 'u' if you want to.) One of CSS's
               predefined colour or system colour names, or a #
               followed by 3 or 6 hex digits, or the 'rgb(...)'
               format (rgba is supported, too)
 &lt;counter&gt;     counter(...)
 &lt;frequency&gt;   A unit of Hz or kHz
 &lt;identifier&gt;  An identifier token
 &lt;integer&gt;     An integer (really?!)
 &lt;length&gt;      Number followed by a length unit (em, ex, px, in, cm,
               mm, pt, pc)
 &lt;number&gt;      A number token
 &lt;percentage&gt;  Number followed by %
 &lt;shape&gt;       rect(...)
 &lt;string&gt;      A string token
 &lt;str/words&gt;   A sequence of identifiers or a single string (e.g., a
               font name)
 &lt;time&gt;        A unit of seconds or milliseconds
 &lt;url&gt;         A URL token
    </pre> <p>The format for a shorthand property can contain the name of a sub-property in single ASCII quotes.</p> <p>All other characters are understood verbatim.</p> <p>It is not necessary to include the word 'inherit' in the format, since every property supports that.</p> <p>&quot;&lt;counter&gt;&quot; makes use of the specification for the list-style-type property. So if you modify the latter, it will affect &quot;&lt;counter&gt;&quot; as well.</p> </dd> 
<dt>default</dt> 
<dd>The default value. This only applies to simple properties.</dd> 
<dt>inherit</dt> 
<dd>Whether the property is inherited.</dd> 
<dt>special_values</dt> 
<dd>A hash ref of values that are replaced with other values (e.g., &quot;caption =&gt; '13px sans-serif'&quot;.) The keys are lowercase identifier names. <p>This feature only applies to single identifiers. In fact, it exists solely for the font property's use.</p> </dd> 
<dt>list</dt> 
<dd>Set to true if the property is a list of values. The capturing parentheses in the format determine the individual values of the list. <p>This applies to simple properties only.</p> </dd> 
<dt>properties</dt> 
<dd>For a shorthand property, list the sub-properties here. The keys are the property names. The values are array refs. The elements within the arrays are numbers indicating which captures in the format are to be used for the sub-property's value. They are tried one after the other. Whichever is the first that matches (null matches not counting) is used. <p>Sub-properties that are referenced in the &quot;format&quot; need not be listed here.</p> </dd> 
<dt>serialise</dt> 
<dd>For shorthand properties only. Set this to a subroutine that serialises the property. It is called with a hashref of sub-properties as its sole argument. The values of the hash are blank for properties that are set to their initial values. This sub is only called when all sub-properties are set.</dd>
</dl> <h3>Example</h3>
<pre>  our $CSS21 = new CSS::DOM::PropertyParser;
  my %properties = (
    azimuth =&gt; {
     format =&gt; '&lt;angle&gt; |
                 [ left-side | far-left | left | center-left |
                   center | center-right | right | far-right |
                   right-inside ] || behind
                | leftwards | rightwards',
     default =&gt; '0',
     inherit =&gt; 1,
    },
   'background-attachment' =&gt; {
     format  =&gt; 'scroll | fixed',
     default =&gt; 'scroll',
     inherit =&gt; 0,
    },
   'background-color' =&gt; {
     format  =&gt; '&lt;colour&gt;',
     default =&gt; 'transparent',
     inherit =&gt; 0,
    },
   'background-image' =&gt; {
     format =&gt; '&lt;url&gt; | none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
   'background-position' =&gt; {
     format =&gt; '[&lt;percentage&gt;|&lt;length&gt;|left|right]
                 [&lt;percentage&gt;|&lt;length&gt;|top|center|bottom]? |
                [top|bottom] [left|center|right]? |
                center [&lt;percentage&gt;|&lt;length&gt;|left|right|top|bottom|
                        center]?',
     default =&gt; '0% 0%',
     inherit =&gt; 0,
    },
    
   'background-repeat' =&gt; {
     format =&gt; 'repeat | repeat-x | repeat-y | no-repeat',
     default =&gt; 'repeat',
     inherit =&gt; 0,
    },
    
    background =&gt; {
     format =&gt; &quot;'background-color' || 'background-image' ||
                'background-repeat' || 'background-attachment' ||
                'background-position'&quot;,
     serialise =&gt; sub {
      my $p = shift;
      my $ret = '';
      for(qw/ background-color background-image background-repeat
              background-attachment background-position /) {
       length $p-&gt;{$_} and $ret .= &quot;$p-&gt;{$_} &quot;;
      }
      chop $ret;
      length $ret ? $ret : 'none'
     },
    },
    
   'border-collapse' =&gt; {
     format =&gt; 'collapse | separate',
     inherit =&gt; 1,
     default =&gt; 'separate',
    },
    
   'border-color' =&gt; {
     format =&gt; '(&lt;colour&gt;)[(&lt;colour&gt;)[(&lt;colour&gt;)(&lt;colour&gt;)?]?]?',
     properties =&gt; {
      'border-top-color' =&gt; [1],
      'border-right-color' =&gt; [2,1],
      'border-bottom-color' =&gt; [3,1],
      'border-left-color' =&gt; [4,2,1],
     },
     serialise =&gt; sub {
       my $p = shift;
       my @vals = map $p-&gt;{&quot;border-$_-color&quot;},
                      qw/top right bottom left/;
       $vals[3] eq $vals[1] and pop @vals,
       $vals[2] eq $vals[0] and pop @vals,
       $vals[1] eq $vals[0] and pop @vals;
       return join &quot; &quot;, @vals;
     },
    },
    
   'border-spacing' =&gt; {
     format =&gt; '&lt;length&gt; &lt;length&gt;?',
     default =&gt; '0',
     inherit =&gt; 1,
    },
    
   'border-style' =&gt; {
     format =&gt; &quot;(none|hidden|dotted|dashed|solid|double|groove|ridge|
                 inset|outset)
                [ (none|hidden|dotted|dashed|solid|double|groove|
                   ridge|inset|outset)
                  [ (none|hidden|dotted|dashed|solid|double|groove|
                     ridge|inset|outset)
                    (none|hidden|dotted|dashed|solid|double|groove|
                     ridge|inset|outset)?
                  ]?
                ]?&quot;,
     properties =&gt; {
      'border-top-style' =&gt; [1],
      'border-right-style' =&gt; [2,1],
      'border-bottom-style' =&gt; [3,1],
      'border-left-style' =&gt; [4,2,1],
     },
     serialise =&gt; sub {
       my $p = shift;
       my @vals = map $p-&gt;{&quot;border-$_-style&quot;},
                      qw/top right bottom left/;
       $vals[3] eq $vals[1] and pop @vals,
       $vals[2] eq $vals[0] and pop @vals,
       $vals[1] eq $vals[0] and pop @vals;
       return join &quot; &quot;, map $_||'none', @vals;
     },
    },
    
   'border-top' =&gt; {
     format =&gt; &quot;'border-top-width' || 'border-top-style' ||
                'border-top-color'&quot;,
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ width style color /) {
         length $p-&gt;{&quot;border-top-$_&quot;}
           and $ret .= $p-&gt;{&quot;border-top-$_&quot;}.&quot; &quot;;
       }
       chop $ret;
       $ret
     },
    },
   'border-right' =&gt; {
     format =&gt; &quot;'border-right-width' || 'border-right-style' ||
                'border-right-color'&quot;,
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ width style color /) {
         length $p-&gt;{&quot;border-right-$_&quot;}
           and $ret .= $p-&gt;{&quot;border-right-$_&quot;}.&quot; &quot;;
       }
       chop $ret;
       $ret
     },
    },
   'border-bottom' =&gt; {
     format =&gt; &quot;'border-bottom-width' || 'border-bottom-style' ||
                'border-bottom-color'&quot;,
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ width style color /) {
         length $p-&gt;{&quot;border-bottom-$_&quot;}
           and $ret .= $p-&gt;{&quot;border-bottom-$_&quot;}.&quot; &quot;;
       }
       chop $ret;
       $ret
     },
    },
   'border-left' =&gt; {
     format =&gt; &quot;'border-left-width' || 'border-left-style' ||
                'border-left-color'&quot;,
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ width style color /) {
         length $p-&gt;{&quot;border-left-$_&quot;}
           and $ret .= $p-&gt;{&quot;border-left-$_&quot;}.&quot; &quot;;
       }
       chop $ret;
       $ret
     },
    },
    
   'border-top-color' =&gt; {
     format =&gt; '&lt;colour&gt;',
     default =&gt; &quot;&quot;,
     inherit =&gt; 0,
    },
   'border-right-color' =&gt; {
     format =&gt; '&lt;colour&gt;',
     default =&gt; &quot;&quot;,
     inherit =&gt; 0,
    },
   'border-bottom-color' =&gt; {
     format =&gt; '&lt;colour&gt;',
     default =&gt; &quot;&quot;,
     inherit =&gt; 0,
    },
   'border-left-color' =&gt; {
     format =&gt; '&lt;colour&gt;',
     default =&gt; &quot;&quot;,
     inherit =&gt; 0,
    },
    
   'border-top-style' =&gt; {
     format =&gt; 'none|hidden|dotted|dashed|solid|double|groove|ridge|
                inset|outset',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
   'border-right-style' =&gt; {
     format =&gt; 'none|hidden|dotted|dashed|solid|double|groove|ridge|
                inset|outset',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
   'border-bottom-style' =&gt; {
     format =&gt; 'none|hidden|dotted|dashed|solid|double|groove|ridge|
                inset|outset',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
   'border-left-style' =&gt; {
     format =&gt; 'none|hidden|dotted|dashed|solid|double|groove|ridge|
                inset|outset',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
   'border-top-width' =&gt; {
     format =&gt; '&lt;length&gt;|thin|thick|medium',
     default =&gt; 'medium',
     inherit =&gt; 0,
    },
   'border-right-width' =&gt; {
     format =&gt; '&lt;length&gt;|thin|thick|medium',
     default =&gt; 'medium',
     inherit =&gt; 0,
    },
   'border-bottom-width' =&gt; {
     format =&gt; '&lt;length&gt;|thin|thick|medium',
     default =&gt; 'medium',
     inherit =&gt; 0,
    },
   'border-left-width' =&gt; {
     format =&gt; '&lt;length&gt;|thin|thick|medium',
     default =&gt; 'medium',
     inherit =&gt; 0,
    },
    
   'border-width' =&gt; {
     format =&gt; &quot;(&lt;length&gt;|thin|thick|medium)
                [ (&lt;length&gt;|thin|thick|medium)
                  [ (&lt;length&gt;|thin|thick|medium)
                    (&lt;length&gt;|thin|thick|medium)?
                  ]?
                ]?&quot;,
     properties =&gt; {
      'border-top-width' =&gt; [1],
      'border-right-width' =&gt; [2,1],
      'border-bottom-width' =&gt; [3,1],
      'border-left-width' =&gt; [4,2,1],
     },
     serialise =&gt; sub {
       my $p = shift;
       my @vals = map $p-&gt;{&quot;border-$_-width&quot;},
                      qw/top right bottom left/;
       $vals[3] eq $vals[1] and pop @vals,
       $vals[2] eq $vals[0] and pop @vals,
       $vals[1] eq $vals[0] and pop @vals;
       return join &quot; &quot;, map length $_ ? $_ : 'medium', @vals;
     },
    },
    
    border =&gt; {
     format =&gt; &quot;(&lt;length&gt;|thin|thick|medium) ||
                (none|hidden|dotted|dashed|solid|double|groove|ridge|
                 inset|outset) || (&lt;colour&gt;)&quot;,
     properties =&gt; {
      'border-top-width' =&gt; [1],
      'border-right-width' =&gt; [1],
      'border-bottom-width' =&gt; [1],
      'border-left-width' =&gt; [1],
      'border-top-style' =&gt; [2],
      'border-right-style' =&gt; [2],
      'border-bottom-style' =&gt; [2],
      'border-left-style' =&gt; [2],
      'border-top-color' =&gt; [3],
      'border-right-color' =&gt; [3],
      'border-bottom-color' =&gt; [3],
      'border-left-color' =&gt; [3],
     },
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ width style color /) {
         my $temp = $p-&gt;{&quot;border-top-$_&quot;};
         for my $side(qw/ right bottom left /) {
           $temp eq $p-&gt;{&quot;border-$side-$_&quot;} or return &quot;&quot;;
         }
         length $temp and $ret .= &quot;$temp &quot;;
       }
       chop $ret;
       $ret
     },
    },
    
    bottom =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
   'caption-side' =&gt; {
     format =&gt; 'top|bottom',
     default =&gt; 'top',
     inherit =&gt; 1,
    },
    
    clear =&gt; {
     format =&gt; 'none|left|right|both',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
    clip =&gt; {
     format =&gt; '&lt;shape&gt;|auto',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
    color =&gt; {
     format =&gt; '&lt;colour&gt;',
     default =&gt; 'rgba(0,0,0,1)',
     inherit =&gt; 1,
    },
    
    content =&gt; {
     format =&gt; '( normal|none|open-quote|close-quote|no-open-quote|
                  no-close-quote|&lt;string&gt;|&lt;url&gt;|&lt;counter&gt;|&lt;attr&gt; )+',
     default =&gt; 'normal',
     inherit =&gt; 0,
     list =&gt; 1,
    },
    
   'counter-increment' =&gt; {
     format =&gt; '[(&lt;identifier&gt;) (&lt;integer&gt;)? ]+ | none',
     default =&gt; 'none',
     inherit =&gt; 0,
     list =&gt; 1,
    },
   'counter-reset' =&gt; {
     format =&gt; '[(&lt;identifier&gt;) (&lt;integer&gt;)? ]+ | none',
     default =&gt; 'none',
     inherit =&gt; 0,
     list =&gt; 1,
    },
    
   'cue-after' =&gt; {
     format =&gt; '&lt;url&gt;|none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
   'cue-before' =&gt; {
     format =&gt; '&lt;url&gt;|none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
    cue =&gt;{
     format =&gt; '(&lt;url&gt;|none) (&lt;url&gt;|none)?',
     properties =&gt; {
      'cue-before' =&gt; [1],
      'cue-after' =&gt; [2,1],
     },
     serialise =&gt; sub {
       my $p = shift;
       my @vals = @$p{&quot;cue-before&quot;, &quot;cue-after&quot;};
       $vals[1] eq $vals[0] and pop @vals;
       return join &quot; &quot;, map length $_ ? $_ : 'none', @vals;
     },
    },
    
    cursor =&gt; {
     format =&gt; '[(&lt;url&gt;) ,]* 
                (auto|crosshair|default|pointer|move|e-resize|
                 ne-resize|nw-resize|n-resize|se-resize|sw-resize|
                 s-resize|w-resize|text|wait|help|progress)',
     default =&gt; 'auto',
     inherit =&gt; 1,
     list =&gt; 1,
    },
    
    direction =&gt; {
     format =&gt; 'ltr|rtl',
     default =&gt; 'ltr',
     inherit =&gt; 1,
    },
    
    display =&gt; {
     format =&gt; 'inline|block|list-item|run-in|inline-block|table|
                inline-table|table-row-group|table-header-group|
                table-footer-group|table-row|table-column-group|
                table-column|table-cell|table-caption|none',
     default =&gt; 'inline',
     inherit =&gt; 0,
    },
    
    elevation =&gt; {
     format =&gt; '&lt;angle&gt;|below|level|above|higher|lower',
     default =&gt; '0',
     inherit =&gt; 1,
    },
    
   'empty-cells' =&gt; {
     format =&gt; 'show|hide',
     default =&gt; 'show',
     inherit =&gt; 1,
    },
    
    float =&gt; {
     format =&gt; 'left|right|none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
   'font-family' =&gt; { # aka typeface
     format =&gt; '(serif|sans-serif|cursive|fantasy|monospace|
                 &lt;str/words&gt;)
                [,(serif|sans-serif|cursive|fantasy|monospace|
                   &lt;str/words&gt;)]*',
     default =&gt; 'Times, serif',
     inherit =&gt; 1,
     list =&gt; 1,
    },
    
   'font-size' =&gt; {
     format =&gt; 'xx-small|x-small|small|medium|large|x-large|xx-large|
                larger|smaller|&lt;length&gt;|&lt;percentage&gt;',
     default =&gt; 'medium',
     inherit =&gt; 1,
    },
    
   'font-style' =&gt; {
     format =&gt; 'normal|italic|oblique',
     default =&gt; 'normal',
     inherit =&gt; 1,
    },
    
   'font-variant' =&gt; {
     format =&gt; 'normal | small-caps',
     default =&gt; 'normal',
     inherit =&gt; 1,
    },
    
   'font-weight' =&gt; {
     format =&gt; 'normal|bold|bolder|lighter|
                100|200|300|400|500|600|700|800|900',
     default =&gt; 'normal',
     inherit =&gt; 1,
    },
    
    font =&gt; {
     format =&gt; &quot;[ 'font-style' || 'font-variant' || 'font-weight' ]?
                'font-size' [ / 'line-height' ]? 'font-family'&quot;,
     special_values =&gt; {
       caption =&gt; '13px Lucida Grande, sans-serif',
       icon =&gt; '13px Lucida Grande, sans-serif',
       menu =&gt; '13px Lucida Grande, sans-serif',
      'message-box' =&gt; '13px Lucida Grande, sans-serif',
      'small-caption' =&gt; '11px Lucida Grande, sans-serif',
      'status-bar' =&gt; '10px Lucida Grande, sans-serif',
     },
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ style variant weight /) {
         length $p-&gt;{&quot;font-$_&quot;}
           and $ret .= $p-&gt;{&quot;font-$_&quot;}.&quot; &quot;;
       }
       $ret .= length $p-&gt;{'font-size'}
               ? $p-&gt;{'font-size'}
               : 'medium';
       $ret .= &quot;/$p-&gt;{'line-height'}&quot; if length $p-&gt;{'line-height'};
       $ret .= &quot; &quot; . ($p-&gt;{'font-family'} || &quot;Times, serif&quot;);
       $ret
     },
    },
    
    height =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
    left =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
   'letter-spacing' =&gt; { # aka tracking
     format =&gt; 'normal|&lt;length&gt;',
     default =&gt; 'normal',
     inherit =&gt; 1,
    },
    
   'line-height' =&gt; { # aka leading
     format =&gt; 'normal|&lt;number&gt;|&lt;length&gt;|&lt;percentage&gt;',
     default =&gt; &quot;normal&quot;,
     inherit =&gt; 1,
    },
    
   'list-style-image' =&gt; {
     format =&gt; '&lt;url&gt;|none',
     default =&gt; 'none',
     inherit =&gt; 1,
    },
    
   'list-style-position' =&gt; {
     format =&gt; 'inside|outside',
     default =&gt; 'outside',
     inherit =&gt; 1,
    },
    
   'list-style-type' =&gt; {
     format =&gt; 'disc|circle|square|decimal|decimal-leading-zero|
                lower-roman|upper-roman|lower-greek|lower-latin|
                upper-latin|armenian|georgian|lower-alpha|
                upper-alpha',
     default =&gt; 'disc',
     inherit =&gt; 1,
    },
    
   'list-style' =&gt; {
     format =&gt; &quot;'list-style-type'||'list-style-position'||
                'list-style-image'&quot;,
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ type position image /) {
         $p-&gt;{&quot;list-style-$_&quot;}
           and $ret .= $p-&gt;{&quot;list-style-$_&quot;}.&quot; &quot;;
       }
       chop $ret;
       $ret || 'disc'
     },
    },
    
   'margin-right' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; '0',
     inherit =&gt; 0,
    },
   'margin-left' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; '0',
     inherit =&gt; 0,
    },
   'margin-top' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; '0',
     inherit =&gt; 0,
    },
   'margin-bottom' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; '0',
     inherit =&gt; 0,
    },
    
    margin =&gt; {
     format =&gt; &quot;(&lt;length&gt;|&lt;percentage&gt;|auto)
                [ (&lt;length&gt;|&lt;percentage&gt;|auto)
                  [ (&lt;length&gt;|&lt;percentage&gt;|auto)
                    (&lt;length&gt;|&lt;percentage&gt;|auto)?
                  ]?
                ]?&quot;,
     properties =&gt; {
      'margin-top' =&gt; [1],
      'margin-right' =&gt; [2,1],
      'margin-bottom' =&gt; [3,1],
      'margin-left' =&gt; [4,2,1],
     },
     serialise =&gt; sub {
       my $p = shift;
       my @vals = map $p-&gt;{&quot;margin-$_&quot;},
                      qw/top right bottom left/;
       $vals[3] eq $vals[1] and pop @vals,
       $vals[2] eq $vals[0] and pop @vals,
       $vals[1] eq $vals[0] and pop @vals;
       return join &quot; &quot;, map $_ || 0, @vals;
     },
    },
    
   'max-height' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
   'max-width' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
   'min-height' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
   'min-width' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|none',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
    orphans =&gt; {
     format =&gt; '&lt;integer&gt;',
     default =&gt; 2,
     inherit =&gt; 1,
    },
    
   'outline-color' =&gt; {
     format =&gt; '&lt;colour&gt;|invert',
     default =&gt; 'invert',
     inherit =&gt; 0,
    },
    
   'outline-style' =&gt; {
     format =&gt; 'none|hidden|dotted|dashed|solid|double|groove|ridge|
                inset|outset',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
   'outline-width' =&gt; {
     format =&gt; '&lt;length&gt;|thin|thick|medium',
     default =&gt; 'medium',
     inherit =&gt; 0,
    },
    
    outline =&gt; {
     format =&gt; &quot;'outline-color'||'outline-style'||'outline-width'&quot;,
     serialise =&gt; sub {
       my $p = shift;
       my $ret = '';
       for(qw/ color style width /) {
         length $p-&gt;{&quot;outline-$_&quot;}
           and $ret .= $p-&gt;{&quot;outline-$_&quot;}.&quot; &quot;;
       }
       chop $ret;
       length $ret ? $ret : 'invert';
     },
    },
    
    overflow =&gt; {
     format =&gt; 'visible|hidden|scroll|auto',
     default =&gt; 'visible',
     inherit =&gt; 0,
    },
    
   'padding-top' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;',
     default =&gt; 0,
     inherit =&gt; 0,
    },
   'padding-right' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;',
     default =&gt; 0,
     inherit =&gt; 0,
    },
   'padding-bottom' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;',
     default =&gt; 0,
     inherit =&gt; 0,
    },
   'padding-left' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;',
     default =&gt; 0,
     inherit =&gt; 0,
    },
    
    padding =&gt; {
     format =&gt; &quot;(&lt;length&gt;|&lt;percentage&gt;)
                [ (&lt;length&gt;|&lt;percentage&gt;)
                  [ (&lt;length&gt;|&lt;percentage&gt;)
                    (&lt;length&gt;|&lt;percentage&gt;)?
                  ]?
                ]?&quot;,
     properties =&gt; {
      'padding-top' =&gt; [1],
      'padding-right' =&gt; [2,1],
      'padding-bottom' =&gt; [3,1],
      'padding-left' =&gt; [4,2,1],
     },
     serialise =&gt; sub {
       my $p = shift;
       my @vals = map $p-&gt;{&quot;padding-$_&quot;},
                      qw/top right bottom left/;
       $vals[3] eq $vals[1] and pop @vals,
       $vals[2] eq $vals[0] and pop @vals,
       $vals[1] eq $vals[0] and pop @vals;
       return join &quot; &quot;, map $_ || 0, @vals;
     },
    },
    
   'page-break-after' =&gt; {
     format =&gt; 'auto|always|avoid|left|right',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
   'page-break-before' =&gt; {
     format =&gt; 'auto|always|avoid|left|right',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
   'page-break-inside' =&gt; {
     format =&gt; 'avoid|auto',
     default =&gt; 'auto',
     inherit =&gt; 1,
    },
    
   'pause-after' =&gt; {
      format =&gt; '&lt;time&gt;|&lt;percentage&gt;',
      default =&gt; 0,
      inherit =&gt; 0,
    },
   'pause-before' =&gt; {
      format =&gt; '&lt;time&gt;|&lt;percentage&gt;',
      default =&gt; 0,
      inherit =&gt; 0,
    },
    
    pause =&gt; {
     format =&gt; '(&lt;time&gt;|&lt;percentage&gt;)(&lt;time&gt;|&lt;percentage&gt;)?',
     properties =&gt; {
      'pause-before' =&gt; [1],
      'pause-after' =&gt; [2,1],
     }
    },
    
   'pitch-range' =&gt; {
     format =&gt; '&lt;number&gt;',
     default =&gt; 50,
     inherit =&gt; 1,
    },
    
    pitch =&gt; {
     format =&gt; '&lt;frequency&gt;|x-low|low|medium|high|x-high',
     default =&gt; 'medium',
     inherit =&gt; 1,
    },
    
   'play-during' =&gt; {
      format =&gt; '&lt;url&gt; [ mix || repeat ]? | auto | none',
      default =&gt; 'auto',
      inherit =&gt; 0,
    },
    
    position =&gt; {
     format =&gt; 'static|relative|absolute|fixed',
     default =&gt; 'relative',
     inherit =&gt; 0,
    },
    
    quotes =&gt; {
     format =&gt; '[(&lt;string&gt;)(&lt;string&gt;)]+|none',
     default =&gt; 'none',
     inherit =&gt; 1,
     list =&gt; 1,
    },
    
    richness =&gt; {
     format =&gt; '&lt;number&gt;',
     default =&gt; 50,
     inherit =&gt; 1,
    },
    
    right =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
   'speak-header' =&gt; {
     format =&gt; 'once|always',
     default =&gt; 'once',
     inherit =&gt; 1,
    },
    
   'speak-numeral' =&gt; {
     format =&gt; 'digits|continuous',
     default =&gt; 'continuous',
     inherit =&gt; 1,
    },
    
   'speak-punctuation' =&gt; {
     format =&gt; 'code|none',
     default =&gt; 'none',
     inherit =&gt; 1,
    },
    
    speak =&gt; {
     format =&gt; 'normal|none|spell-out',
     default =&gt; 'normal',
     inherit =&gt; 1,
    },
    
   'speech-rate' =&gt; {
     format =&gt; '&lt;number&gt;|x-slow|slow|medium|fast|x-fast|faster|slower',
     default =&gt; 'medium',
     inherit =&gt; 1,
    },
    
    stress =&gt; {
     format =&gt; '&lt;number&gt;',
     default =&gt; 50,
     inherit =&gt; 1,
    },
    
   'table-layout' =&gt; {
     format =&gt; 'auto|fixed',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
   'text-align' =&gt; {
     format =&gt; 'left|right|center|justify|auto',
     default =&gt; 'auto',
     inherit =&gt; 1,
    },
    
   'text-decoration' =&gt; {
     format =&gt; 'none | underline||overline||line-through||blink ',
     default =&gt; 'none',
     inherit =&gt; 0,
    },
    
   'text-indent' =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;',
     default =&gt; 0,
     inherit =&gt; 1,
    },
    
   'text-transform' =&gt; {
     format =&gt; 'capitalize|uppercase|lowercase|none',
     default =&gt; 'none',
     inherit =&gt; 1,
    },
    
    top =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
   'unicode-bidi' =&gt; {
     format =&gt; 'normal|embed|bidi-override',
     default =&gt; 'normal',
     inherit =&gt; 0,
    },
    
   'vertical-align' =&gt; {
     format =&gt; 'baseline|sub|super|top|text-top|middle|bottom|
                text-bottom|&lt;percentage&gt;|&lt;length&gt;',
     default =&gt; 'baseline',
     inherit =&gt; 0,
    },
    
    visibility =&gt; {
     format =&gt; 'visible|hidden|collapse',
     default =&gt; 'visible',
     inherit =&gt; 1,
    },
    
   'voice-family' =&gt; {
     format =&gt; '(male|female|child|&lt;str/words&gt;)
                [, (male|female|child|&lt;str/words&gt;) ]*',
     default =&gt; '',
     inherit =&gt; 1,
     list =&gt; 1,
    },
    
    volume =&gt; {
     format =&gt; '&lt;number&gt;|&lt;percentage&gt;|silent|x-soft|soft|medium|loud|
                x-loud',
     default =&gt; 'medium',
     inherit =&gt; 1,
    },
    
   'white-space' =&gt;   {
     format =&gt; 'normal|pre|nowrap|pre-wrap|pre-line',
     default =&gt; 'normal',
     inherit =&gt; 1,
    },
    
    widows =&gt; {
     format =&gt; '&lt;integer&gt;',
     default =&gt; 2,
     inherit =&gt; 1,
    },
    
    width =&gt; {
     format =&gt; '&lt;length&gt;|&lt;percentage&gt;|auto',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
    
   'word-spacing' =&gt; {
     format =&gt; 'normal|&lt;length&gt;',
     default =&gt; 'normal',
     inherit =&gt; 1,
    },
    
   'z-index' =&gt; {
     format =&gt; 'auto|&lt;integer&gt;',
     default =&gt; 'auto',
     inherit =&gt; 0,
    },
  );
  $CSS21-&gt;add_property( $_ =&gt; $properties{$_} ) for keys %properties;
</pre> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
