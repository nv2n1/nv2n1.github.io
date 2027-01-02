---
title: "GO::Utils(3)"
name: "go-utils"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-utils/"
description: "GO::Utils – utilities for GO modules"
---

<p>GO::Utils – utilities for GO modules</p> <h3><b>rearrange()</b></h3>
<pre> Usage    : n/a
 Function : Rearranges named parameters to requested order.
 Returns  : @params - an array of parameters in the requested order.
 Argument : $order : a reference to an array which describes the desired
                     order of the named parameters.
            @param : an array of parameters, either as a list (in
                     which case the function simply returns the list),
                     or as an associative array (in which case the
                     function sorts the values according to @{$order}
                     and returns that new array.
 Exceptions : carps if a non-recognised parameter is sent
</pre> <h3><b>get_param()</b></h3>
<p>Usage : get_param('name',(-att1=&gt;'ben',-name=&gt;'the_name')) Function : Fetches a named parameter. Returns : The value of the requested parameter. Argument : $name : The name of the the parameter desired <br/> @param : an array of parameters, as an associative array Exceptions : carps if a non-recognised parameter is sent</p>
<p>Based on <b>rearrange()</b>, which is originally from CGI.pm by Lincoln Stein and BioPerl by Richard Resnick. See <b>rearrange()</b> for details.</p> <h3>remove_duplicates</h3>
<p>remove duplicate items from an array</p>

<pre> usage: remove_duplicates(\@arr)
</pre>
<p>affects the array passed in, and returns the modified array</p> <h2>merge_hashes</h2>
<p>joins two hashes together</p>

<pre> usage: merge_hashes(\%h1, \%h2);
</pre>
<p>%h1 will now contain the key/val pairs of %h2 as well. if there are key conflicts, %h2 values will take precedence.</p> <h2>get_method_ref</h2>
<pre> returns a pointer to a particular objects method
 e.g.   my $length_f = get_method_ref($seq, 'length');
        $len = &amp;$length_f();
</pre> <h3>pset2hash</h3>
<pre>  Usage   - my $h = pset2hash([{name=&gt;&quot;id&quot;, value=&gt;&quot;56&quot;}, {name=&gt;&quot;name&quot;, value=&gt;&quot;jim&quot;}]);
  Returns - hashref
  Args    - arrayref of name/value keyed hashrefs
</pre> <h3>spell_greek</h3>
<p>takes a word as a parameter and spells out any greek symbols encoded within (eg s/&amp;agr;/alpha/g)</p> <h3>check_obj_graph</h3>
<pre>  Usage   -
  Returns - true if cycle detected
  Args    - any object
</pre>
