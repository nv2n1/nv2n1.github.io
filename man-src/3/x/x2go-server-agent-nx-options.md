---
title: "X2Go::Server::Agent::NX::Options(3)"
name: "x2go-server-agent-nx-options"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x2go-server-agent-nx-options/"
description: "X2Go::Server::Agent::NX::Options – NX Options modification module"
---

<p>X2Go::Server::Agent::NX::Options – NX Options modification module</p> <h2>SYNOPSIS</h2>
<pre><code> use X2Go::Server::Agent::NX::Options;
 # Options string, probably read in from somewhere, but
 # hardcoded here.
 my $options = 'some=option,another=opt,more=values,some=override,more=data:90';
 # Parse into an intermediate form.
 my $intermediate = X2Go::Server::Agent::NX::Options::parse_options ($options);
 # Check for errors.
 die "Unable to parse option string, aborting.\n" unless (defined ($intermediate));
 # (Optionally) compact it, this should make the duplicated "some" and "more"
 # keys unique.
 $intermediate = X2Go::Server::Agent::NX::Options::compact_intermediate ($intermediate);
 # Error handling ...
 die "Unable to compact intermediate array, aborting.\n" unless (defined ($intermediate));
 # Add to options string.
 my $transform_op = '+new=value';
 # Parse and sanitize transform string.
 my $interpreted_transform_ref = X2Go::Server::Agent::NX::Options::interpret_transform ($transform_op);
 # Error handling ...
 die "Invalid transformation passed, aborting.\n" unless (defined ($interpreted_transform_ref));
 # Extract transformation data.
 my ($transform_mode, $sanitized_transform) = @{$interpreted_transform_ref};
 # Apply transformation.
 $intermediate = X2Go::Server::Agent::NX::Options::transform_intermediate ($intermediate, $transform_mode, $sanitized_transform);
 # Error handling ...
 die "Error while transforming intermediate representation, aborting.\n" unless (defined ($intermediate));
 # Try to remove a combination which doesn't exist, this should not modify the
 # intermediate.
 # No more comments for things that were already explained.
 $transform_op = '-another=doesnotexist';
 $interpreted_transform_ref = X2Go::Server::Agent::NX::Options::interpret_transform ($transform_op);
 die "Invalid transformation passed, aborting.\n" unless (defined ($interpreted_transform_ref));
 ($transform_mode, $sanitized_transform) = @{$interpreted_transform_ref};
 $intermediate = X2Go::Server::Agent::NX::Options::transform_intermediate ($intermediate, $transform_mode, $sanitized_transform);
 die "Error while transforming intermediate representation, aborting.\n" unless (defined ($intermediate));
 # Remove a key unconditionally, this should change the intermediate.
 $transform_op = '-some';
 $interpreted_transform_ref = X2Go::Server::Agent::NX::Options::interpret_transform ($transform_op);
 die "Invalid transformation passed, aborting.\n" unless (defined ($interpreted_transform_ref));
 ($transform_mode, $sanitized_transform) = @{$interpreted_transform_ref};
 $intermediate = X2Go::Server::Agent::NX::Options::transform_intermediate ($intermediate, $transform_mode, $sanitized_transform);
 die "Error while transforming intermediate representation, aborting.\n" unless (defined ($intermediate));
 # Modify/update a key.
 $transform_op = '+another=newval';
 $interpreted_transform_ref = X2Go::Server::Agent::NX::Options::interpret_transform ($transform_op);
 die "Invalid transformation passed, aborting.\n" unless (defined ($interpreted_transform_ref));
 ($transform_mode, $sanitized_transform) = @{$interpreted_transform_ref};
 $intermediate = X2Go::Server::Agent::NX::Options::transform_intermediate ($intermediate, $transform_mode, $sanitized_transform);
 die "Error while transforming intermediate representation, aborting.\n" unless (defined ($intermediate));
 # Extract the "more" key.
 my $extract = X2Go::Server::Agent::NX::Options::extract_element ($intermediate, q{more});
 # Error handling ...
 die "Unable to extract 'more' key from intermediate, aborting.\n" unless defined ($extract);
 # Fetching multiple elements could be fine, for instance when the intermediate is not compact.
 # Hence, this need not be a general error, but we'll treat it as one here.
 die "Extract operation returned more than one element, this should not happen with a compacted intermediate, aborting.\n" if (1 &lt; scalar (@{$extract}));
 # Likewise, it would be okay for the result to be empty, but not for us right here.
 die "Extract operation returned no result, aborting.\n" if (1 &gt; scalar (@{$extract}));
 my $extracted_kv = q{};
 # Now, get the actual data in a presentable form.
 foreach my $entry (@{$extract}) {
   foreach my $key (%{$entry}) {
     $extracted_kv .= $key;
     my $value = $entry-&gt;{$key};
     if (defined ($value)) {
       $extracted_kv .= q{=} . $value;
     }
     last;
   }
   last;
 }
 # At this point, $extracted_kv should be "more=data".
 # Yet again, but this time extracting a key which does not exist.
 $extract =  X2Go::Server::Agent::NX::Options::extract_element ($intermediate, q{nosuchey});
 # Error handling ...
 die "Unable to extract 'nosuchkey' key from intermediate, aborting.\n" unless defined ($extract);
 # Should be empty.
 die "Extract operation returned a result, aborting.\n" if (0 &lt; scalar (@{$extract}));
 # Transform back into a string.
 my $out = X2Go::Server::Agent::NX::Options::intermediate_to_string ($intermediate);
 # Error handling ...
 die "Unable to transform intermediate back into string, aborting.\n" unless (defined ($out));
 # At this point, $out should be 'another=newval,more=data,new=value:90'.</code></pre><h2>DESCRIPTION</h2>
<p>Use this module to modify or extract data from <b>X2Go/NX Agent</b> options strings. Refer to &quot;OPTIONS STRINGS&quot; for an in-depth description of options strings.</p>
<p>First, transform the input options string into an intermediate representation via &quot;parse_options&quot;. The options string <i>must</i> end with a display specification (i.e., it must end in &quot;:displaynumber&quot;). Parsing errors are indicated by it returning &quot;undef&quot;. The returned value is actually a <i>reference</i> to an <i>array</i> of <i>hash</i> <i>references</i>, but you should make no assumptions to the layout or even its actual format. Treat it like a black box. Crucially, whenever an <i>intermediate</i> is expected, such a <i>reference</i> should be passed.</p>
<p>To remove redundant or empty entries within an options string, pass the <i>intermediate</i> to &quot;compact_intermediate&quot;. This is entirely optional and can be done at any step, as long as an <i>intermediate</i> is available. If you intend to extract data, it is recommended, but not necessary, to compact the <i>intermediate</i> first.</p>
<p>In order to extract key-value pairs, supply the <i>intermediate</i> and a <i>key-value pair</i> to extract to &quot;extract_element&quot;. Its result will be either undefined on error, or a reference to an array consisting of references to hashes. Each hash contains exactly one key-value pair.</p>
<p>The same approach using &quot;extract_element&quot; can be used to check for the existence of either keys or full key-value pairs. If the returned array is empty, no such element exists.</p>
<p>For compacted <i>intermediates</i>, each extraction operation returns an array with at most one hash reference entry. Non-compacted <i>intermediates</i> can contain a key multiple times, so no guarantee regarding the result's magnitude can be given.</p>
<p>To parse transformations, pass each one to &quot;interpret_transform&quot;. Refer to &quot;TRANSFORMATIONS&quot; for documentation on transformation formats. This will either return &quot;undef&quot; on error, or an array of two scalars - the transformation mode (an internal number) and the sanitized transformation string (i.e., the original transformation string with any preceding operator removed).</p>
<p>Pass the <i>intermediate</i>, the <i>transformation mode</i> and the <i>sanitized transformation string</i> to &quot;transform_intermediate&quot; to modify the intermediate value.</p>
<p>Repeat this until the <i>intermediate</i> is modified to your liking.</p>
<p>Finally, pass the <i>intermediate</i> to &quot;intermediate_to_string&quot; in order to parse it back into a normal string. This operation is essentially the opposite of &quot;parse_options&quot;. As usual, &quot;undef&quot; is returned on error.</p>
<p>Generally, parsing an options string to an intermediate via &quot;parse_options&quot; and then immediately parsing it back into a string via &quot;intermediate_to_string&quot; <i>should</i> always produce an options string that is identical to the original options string (assuming no errors occurred).</p>
<p>If this is not the case, please report a bug.</p>
<p>Any subroutines and constants not marked as exportable are <b>explicitly not documented</b> and should be regarded as internal and <b>not be used</b>. There is <b>no</b> guarantee regarding their behavior or existence.</p> <h2>OPTIONS STRINGS</h2>
<p><b>X2Go/NX Agent</b> options strings are fully documented in nxagent's documentation and additional, linked places therein.</p>
<p>This module is not really concerned with the actual content of an options string, but mostly its format.</p>
<p>An options string follows the form [[<i>key</i>[<b>=</b><i>value</i>,]]<b>:</b><i>displaynumber</i>.</p>
<p>This has some interesting implications:</p>
<ul> <li>Key-value pairs are entirely optional. For example, an options string like &quot;:42&quot; is well-formed.</li> <li>Options strings <i>must</i> end with a display number separator, i.e., a <b>colon</b> (&quot;:&quot;) and a display number. <p>No parsing is done on the display number, so any string (even the empty string) is valid as far as this module is concerned.</p> <p>The display number, however, <i>can not</i> contain a <b>colon</b> (&quot;:&quot;), since that would make it a new display number separator.</p> <p>This module will parse the options string from right to left when searching for the display number separator and use the first one it can find.</p> </li> <li>Key-value pairs are separated via a <b>comma</b> (&quot;,&quot;). Hence, this character is not valid in neither keys nor values. As a workaround, it can be URL-encoded, as, e.g., %2C, and then used as part of either keys or values.</li> <li>Key-value pairs can be empty. This is supported and empty key-value pairs will be preserved, but will trigger warnings at parse time. <p>An options string such as &quot;,,,:65&quot; is hence valid.</p> <p>To remove such empty elements, use &quot;compact_intermediate&quot;. An implicit empty element is added whenever the resulting options string would only contain the display number. This one <i>can not</i> be removed, but also won't show up anywhere. Adding any non-empty new key will automatically replace such an empty element, without any need for actual compaction.</p> </li> <li>In a key-value pair, keys and values are separated from each other via an <b>equal sign</b> (&quot;=&quot;). <p>Hence, this character is not a valid part of a key. It can, however, be a valid part of a value.</p> <p>To use this character as part of a key, it can be URL-encoded as, e.g., %3D.</p> <p>While it is legal as part of a value, it is recommended to also URL-encode it when used as part of a value in order to not confuse other parsers.</p> <p>An options string such as &quot;this%3Dis%3Da=key:38&quot; is just as valid as &quot;this=is=a=key:38&quot; or &quot;this=is%3Da%3Dkey:38&quot;.</p> <p>However, the semantics differ. While the latter two key-value pairs are logically equivalent to each other, they are very much different from the first one.</p> <p>For the first case, the <i>key</i> will be &quot;this%3Dis%3Da&quot; (or, logically, also &quot;this=is=a&quot;, which can not be directly represented), while the <i>value</i> will be just &quot;key&quot;.</p> <p>The latter two will parse into a <i>key</i> &quot;this&quot; with a <i>value</i> of &quot;is=a=key&quot; (or, logically equivalent, &quot;is%3Da%3Dkey&quot;).</p> </li> <li>Quoting with any character is unsupported. Quotes and other grouping characters (like <b>curly braces</b> [&quot;{}&quot;]) are seen verbatim without any special meaning.</li> <li>Since options strings are typically parsed by C applications, &quot;NUL&quot; (control) characters are prematurely terminating the string and hence cannot be directly embedded. Indirectly, they can be embedded by URL-encoding them as %00. <p>There is, however, no guarantee that an application unpacking such a string will be able to scan any data after the first embedded &quot;NUL&quot; character.</p> <p>It is highly recommended to avoid using embedded &quot;NUL&quot; characters.</p> <p>This module will not explicitly scan for them, and, hence, also not issue warnings related to those characters.</p> </li> <li>There are no provisions (other than the mentioned invalid characters) on the content of keys and values. <p>Importantly, this also means that the same key can show up multiple times in the options string. Semantically, this is redundant, since only the last occurrence of a key (assuming the options string is parsed from left to right) will take any effect. Syntactically, it's completely legal, though.</p> <p>It is recommended to avoid duplicate keys in the input options string.</p> <p>Note that, due to the nature of the supported transformations, keys can not be duplicated with this module.</p> <p>To remove duplicated keys, use &quot;compact_intermediate&quot;. This will preserve the order in a first-seen fashion.</p> <p>Additionally, most non-printable control characters can be used verbatim. This includes, but is not limited to, characters like &quot;LF&quot; (&quot;\n&quot;), &quot;TAB&quot; (&quot;\t&quot;) and &quot;VT&quot; (&quot;\v&quot;).</p> <p>Naturally, it is recommended to avoid such characters.</p> </li> <li>A key-value pair with an empty key but a non-empty value is allowed. <p>Likewise, a key-value pair with a non-empty key, but an empty value is allowed. In this case, the value will be interpreted as an empty string in order to differentiate it from a non-existent value.</p> </li>
</ul> <h2>TRANSFORMATIONS</h2>
<p>Transformations follow the form [<b>+</b>]|<b>-</b><i>key</i>[<b>=</b><i>value</i>], which means that:</p>
<ul> <li>They can be prefixed with a <b>plus</b> character (&quot;+&quot;) to indicate either additions or modifications. A missing prefix character is interpreted like a <b>plus</b> character. <p>If the given <i>key</i> already exists in the intermediate, the key-value pair will be updated with the provided <i>value</i> (if any), or a new key-value pair added.</p> <p>Insertions always take place at the end of the intermediate.</p> <p>The <i>value</i> can be omitted, in which case <i>key</i> will be added without a value on insertions or a potentially existing value removed on updates.</p> </li> <li>If they are prefixed with a <b>minus</b> character (&quot;-&quot;), deletion mode is activated. <p>If the given <i>key</i> is not part of the intermediate, no deletion will occur.</p> <p>Otherwise, the optional <i>value</i> determines deletion: if no value has been provided, <i>key</i> will be removed from the intermediate regardless of its value. If the optional <i>value</i> has been provided, <i>key</i> will only be removed if both values match.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>This manual has been written by Mihai Moldovan &lt;ionic@ionic.de&gt; &lt;mailto:ionic@ionic.de&gt; for the X2Go project (&lt;https://www.x2go.org&gt;).</p>
