---
title: "AnyEvent::XMPP::Util(3)"
name: "anyevent-xmpp-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-util/"
description: "AnyEvent::XMPP::Util – Utility functions for AnyEvent::XMPP"
---

<p>AnyEvent::XMPP::Util – Utility functions for AnyEvent::XMPP</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Util qw/split_jid/;
   ...</code></pre><h2>FUNCTIONS</h2>
<p>These functions can be exported if you want:</p>
<dl> 
<dt><b>resourceprep ($string)</b></dt> 
<dd>This function applies the stringprep profile for resources to $string and returns the result.</dd> 
<dt><b>nodeprep ($string)</b></dt> 
<dd>This function applies the stringprep profile for nodes to $string and returns the result.</dd> 
<dt><b>prep_join_jid ($node, </b><b>$domain</b><b>, </b><b>$resource</b><b>)</b></dt> 
<dd>This function joins the parts $node, $domain and $resource to a full jid and applies stringprep profiles. If the profiles couldn't be applied undef will be returned.</dd> 
<dt><b>join_jid ($user, </b><b>$domain</b><b>, </b><b>$resource</b><b>)</b></dt> 
<dd>This is a plain concatenation of $user, $domain and $resource without stringprep. <p>See also prep_join_jid</p> </dd> 
<dt><b>split_uri ($uri)</b></dt> 
<dd>This function splits up the $uri into service and node part and will return them as list.  <pre>   my ($service, $node) = split_uri ($uri);
    </pre> </dd> 
<dt><b>split_jid ($jid)</b></dt> 
<dd>This function splits up the $jid into user/node, domain and resource part and will return them as list.  <pre>   my ($user, $host, $res) = split_jid ($jid);
    </pre> </dd> 
<dt><b>node_jid ($jid)</b></dt> 
<dd>See &quot;prep_res_jid&quot; below.</dd> 
<dt><b>domain_jid ($jid)</b></dt> 
<dd>See &quot;prep_res_jid&quot; below.</dd> 
<dt><b>res_jid ($jid)</b></dt> 
<dd>See &quot;prep_res_jid&quot; below.</dd> 
<dt><b>prep_node_jid ($jid)</b></dt> 
<dd>See &quot;prep_res_jid&quot; below.</dd> 
<dt><b>prep_domain_jid ($jid)</b></dt> 
<dd>See &quot;prep_res_jid&quot; below.</dd> 
<dt><b>prep_res_jid ($jid)</b></dt> 
<dd>These functions return the corresponding parts of a JID. The &quot;prep_&quot; prefixed JIDs return the stringprep'ed versions.</dd> 
<dt><b>stringprep_jid ($jid)</b></dt> 
<dd>This applies stringprep to all parts of the jid according to the RFC 3920. Use this if you want to compare two jids like this:  <pre>   stringprep_jid ($jid_a) eq stringprep_jid ($jid_b)
    </pre> <p>This function returns undef if the $jid couldn't successfully be parsed and the preparations done.</p> </dd> 
<dt><b>cmp_jid ($jid1, </b><b>$jid2</b><b>)</b></dt> 
<dd>This function compares two jids $jid1 and $jid2 whether they are equal.</dd> 
<dt><b>cmp_bare_jid ($jid1, </b><b>$jid2</b><b>)</b></dt> 
<dd>This function compares two jids $jid1 and $jid2 whether their bare part is equal.</dd> 
<dt><b>prep_bare_jid ($jid)</b></dt> 
<dd>This function makes the jid $jid a bare jid, meaning: it will strip off the resource part. With stringprep.</dd> 
<dt><b>bare_jid ($jid)</b></dt> 
<dd>This function makes the jid $jid a bare jid, meaning: it will strip off the resource part. But without stringprep.</dd> 
<dt><b>is_bare_jid ($jid)</b></dt> 
<dd>This method returns a boolean which indicates whether $jid is a bare JID.</dd> 
<dt><b>filter_xml_chars ($string)</b></dt> 
<dd>This function removes all characters from $string which are not allowed in XML and returns the new string.</dd> 
<dt><b>filter_xml_attr_hash_chars ($hashref)</b></dt> 
<dd>This runs all values of the $hashref through &quot;filter_xml_chars&quot; (see above) and changes them in-place!</dd> 
<dt><b>simxml ($w, </b><b>%xmlstruct</b><b>)</b></dt> 
<dd>This function takes a XML::Writer as first argument ($w) and the rest key value pairs:  <pre>   simxml ($w,
      defns    =&gt; '&lt;xmlnamespace&gt;',
      node     =&gt; &lt;node&gt;,
      prefixes =&gt; { prefix =&gt; namespace, ... },
   );
    </pre> <p>Where node is:</p>  <pre>   &lt;node&gt; := {
                ns =&gt; '&lt;xmlnamespace&gt;',
                name =&gt; 'tagname',
                attrs =&gt; [ 'name', 'value', 'name2', 'value2', ... ],
                childs =&gt; [ &lt;node&gt;, ... ]
             }
           | {
                dns =&gt; '&lt;xmlnamespace&gt;',  # this will set that namespace to
                                          # the default namespace before using it.
                name =&gt; 'tagname',
                attrs =&gt; [ 'name', 'value', 'name2', 'value2', ... ],
                childs =&gt; [ &lt;node&gt;, ... ]
             }
           | sub { my ($w) = @_; ... } # with $w being a XML::Writer object
           | &quot;textnode&quot;
    </pre> <p>Please note: &quot;childs&quot; stands for &quot;child sequence&quot; :-)</p> <p>Also note that if you omit the &quot;ns&quot; key for nodes there is a fall back to the namespace of the parent element or the last default namespace. This makes it easier to write things like this:</p>  <pre>   {
      defns =&gt; 'muc_owner',
      node =&gt; { name =&gt; 'query' }
   }
    </pre> <p>(Without having to include &quot;ns&quot; in the node.)</p> <p>Please note that all attribute values and character data will be filtered by &quot;filter_xml_chars&quot;.</p> <p>This is a bigger example:</p>  <pre>   ...
   $msg-&gt;append_creation( sub {
      my($w) = @_;
      simxml($w,
         defns =&gt; 'muc_user',   # sets the default namepsace for all following elements
         node  =&gt; {
            name =&gt; 'x',        # element 'x' in namespace 'muc_user'
            childs =&gt; [
               {
                  'name' =&gt; 'invite', # element 'invite' in namespace 'muc_user'
                  'attrs' =&gt; [ 'to', $to_jid ], # to=&quot;$to_jid&quot; attribute for 'invite'
                  'childs' =&gt; [         
                     { # the &lt;reason&gt;$reason&lt;/reason&gt; element in the invite element
                       'name' =&gt; 'reason', 
                       childs =&gt; [ $reason ]
                     }
                  ],
               }
            ]
         }
      );
   });
    </pre> </dd> 
<dt><b>to_xmpp_time ($sec, </b><b>$min</b><b>, </b><b>$hour</b><b>, </b><b>$tz</b><b>, </b><b>$secfrac</b><b>)</b></dt> 
<dd>This function transforms a time to the XMPP date time format. The meanings and value ranges of $sec, ..., $hour are explained in the perldoc of Perl's builtin &quot;localtime&quot;. <p>$tz has to be either &quot;UTC&quot; or of the form &quot;[+-]hh:mm&quot;, it can be undefined and wont occur in the time string then.</p> <p>$secfrac are optional and can be the fractions of the second.</p> <p>See also XEP-0082.</p> </dd> 
<dt><b>to_xmpp_datetime ($sec,$min,$hour,$mday,$mon,$year,$tz, </b><b>$secfrac</b><b>)</b></dt> 
<dd>This function transforms a time to the XMPP date time format. The meanings of $sec, ..., $year are explained in the perldoc of Perl's &quot;localtime&quot; builtin and have the same value ranges. <p>$tz has to be either &quot;Z&quot; (for UTC) or of the form &quot;[+-]hh:mm&quot; (offset from UTC), if it is undefined &quot;Z&quot; will be used.</p> <p>$secfrac are optional and can be the fractions of the second.</p> <p>See also XEP-0082.</p> </dd> 
<dt><b>from_xmpp_datetime ($string)</b></dt> 
<dd>This function transforms the $string which is either a time or datetime in XMPP format. If the string was not in the right format an empty list is returned. Otherwise this is returned:  <pre>   my ($sec, $min, $hour, $mday, $mon, $year, $tz, $secfrac)
      = from_xmpp_datetime ($string);
    </pre> <p>For the value ranges and semantics of $sec, ..., $srcfrac please look at the documentation for &quot;to_xmpp_datetime&quot;.</p> <p>$tz and $secfrac might be undefined.</p> <p>If $tz is undefined the timezone is to be assumed to be UTC.</p> <p>If $string contained just a time $mday, $mon and $year will be undefined.</p> <p>See also XEP-0082.</p> </dd> 
<dt><b>xmpp_datetime_as_timestamp ($string)</b></dt> 
<dd>This function takes the same arguments as &quot;from_xmpp_datetime&quot;, but returns a unix timestamp, like &quot;time ()&quot; would. <p>This function requires the POSIX module.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
