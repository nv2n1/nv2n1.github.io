---
title: "Zonemaster::Engine::Profile(3)"
name: "zonemaster-engine-profile"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-profile/"
description: "Zonemaster::Engine::Profile – A simple system for configuring Zonemaster Engine"
---

<p>Zonemaster::Engine::Profile – A simple system for configuring Zonemaster Engine</p> <h2>SYNOPSIS</h2>
<p>This module has two parts:</p><ul> <li>a <i>profile</i> representation class</li> <li>a global profile object (the <i>effective profile</i>) that configures Zonemaster Engine</li>
</ul><p>A profile consists of a collection of named properties.</p><p>The properties determine the configurable behaviors of Zonemaster Engine with regard to what tests are to be performed, how they are to be performed, and how the results are to be analyzed. For details on available properties see the "PROFILE PROPERTIES" section.</p><p>Here is an example for updating the effective profile with values from a given file and setting all properties not mentioned in the file to default values. For details on the file format see the "REPRESENTATIONS" section.</p><pre><code>    use Zonemaster::Engine::Profile;
    my $json    = read_file( "/path/to/foo.profile" );
    my $foo     = Zonemaster::Engine::Profile-&gt;from_json( $json );
    my $profile = Zonemaster::Engine::Profile-&gt;default;
    $profile-&gt;merge( $foo );
    Zonemaster::Engine::Profile-&gt;effective-&gt;merge( $profile );</code></pre><p>Here is an example for serializing the default profile to JSON.</p><pre><code>    my $string = Zonemaster::Engine::Profile-&gt;default-&gt;to_json;</code></pre><p>For any given profile:</p><ul> <li>At any moment, each property is either set or unset.</li> <li>At any moment, every set property has a valid value.</li> <li>It is possible to set the value of each unset property.</li> <li>It is possible to update the value of each set property.</li> <li>It is NOT possible to unset the value of any set property.</li>
</ul><h2>CLASS ATTRIBUTES</h2> <h3>effective</h3>
<p>A Zonemaster::Engine::Profile. This is the effective profile. It serves as the global runtime configuration for Zonemaster Engine. Update it to change the configuration.</p>
<p>The effective profile is initialized with the default values declared in the &quot;PROFILE PROPERTIES&quot; section.</p>
<p>All properties in the effective profile are always set (to valid values).</p> <h2>CLASS METHODS</h2> <h3>new</h3>
<p>A constructor that returns a new profile with all properties unset.</p>

<pre>    my $profile = Zonemaster::Engine::Profile-&gt;new;
</pre> <h3>default</h3>
<p>A constructor that returns a new profile with the default property values declared in the &quot;PROFILE PROPERTIES&quot; section.</p>

<pre>    my $default = Zonemaster::Engine::Profile-&gt;default;
</pre> <h3>from_json</h3>
<p>A constructor that returns a new profile with values parsed from a JSON string.</p>

<pre>    my $profile = Zonemaster::Engine::Profile-&gt;from_json( '{ &quot;no_network&quot;: true }' );
</pre>
<p>The returned profile has set values for all properties specified in the given string. The remaining properties are unset.</p>
<p>Dies if the given string is illegal according to the &quot;JSON REPRESENTATION&quot; section or if the property values are illegal according to the &quot;PROFILE PROPERTIES&quot; section.</p> <h3>from_yaml</h3>
<p>A constructor that returns a new profile with values parsed from a YAML string.</p>

<pre>    my $profile = Zonemaster::Engine::Profile-&gt;from_yaml( &lt;&lt;EOF
    no_network: true
    EOF
    );
</pre>
<p>The returned profile has set values for all properties specified in the given string. The remaining properties are unset.</p>
<p>Dies if the given string is illegal according to the &quot;YAML REPRESENTATION&quot; section or if the property values are illegal according to the &quot;PROFILE PROPERTIES&quot; section.</p> <h2>INSTANCE METHODS</h2> <h3>get</h3>
<p>Get the value of a property.</p>

<pre>    my $value = $profile1-&gt;get( 'net.ipv6' );
</pre>
<p>Returns value of the given property, or &quot;undef&quot; if the property is unset. For boolean properties the returned value is either 1 for true or 0 for false. For properties with complex types, the returned value is a deep copy &lt;https://en.wiktionary.org/wiki/deep_copy#Noun&gt;.</p>
<p>Dies if the given property name is invalid.</p> <h3>set</h3>
<p>Set the value of a property.</p>

<pre>    $profile1-&gt;set( 'net.ipv6', 0 );
</pre>
<p>Takes a property name and value and updates the property accordingly. For boolean properties any truthy value is interpreted as true and any falsy value except &quot;undef&quot; is interpreted as false.</p>
<p>Dies if the given property name is invalid.</p>
<p>Dies if the value is &quot;undef&quot; or otherwise invalid for the given property.</p> <h3>merge</h3>
<p>Merge the profile data of another profile into this one.</p>

<pre>    $profile1-&gt;merge( $other );
</pre>
<p>Properties from the other profile take precedence when the same property name exists in both profiles. The other profile object remains unmodified.</p> <h3>to_json</h3>
<p>Serialize the profile to the &quot;JSON REPRESENTATION&quot; format.</p>

<pre>    my $string = $profile-&gt;to_json();
</pre>
<p>Returns a string.</p> <h3>to_yaml</h3>
<p>Serialize the profile to the &quot;JSON REPRESENTATION&quot; format.</p>

<pre>    my $string = $profile-&gt;to_yaml();
</pre>
<p>Returns a string.</p> <h3>all_properties</h3>
<p>Get the names of all properties.</p>
<p>Returns a sorted list of strings.</p> <h2>SUBROUTINES</h2> <h3>_get_profile_paths</h3>
<p>Internal method used to get all the paths of a nested hashes-of-hashes. It creates a hash where keys are dotted keys of the nested hashes-of-hashes that exist in %profile_properties_details.</p>

<pre>    _get_profile_paths(\%paths, $internal);
</pre> <h3>_get_value_from_nested_hash</h3>
<p>Internal method used to get a value in a nested hashes-of-hashes.</p>

<pre>    _get_value_from_nested_hash( $hash_ref, @path );
</pre>
<p>Where $hash_ref is the hash to explore and @path are the labels of the property to get.</p>

<pre>   @path = split /\./,  q{resolver.defaults.usevc};
</pre> <h3>_set_value_to_nested_hash</h3>
<p>Internal method used to set a value in a nested hashes-of-hashes.</p>

<pre>    _set_value_from_nested_hash( $hash_ref, $value, @path );
</pre>
<p>Where $hash_ref is the hash to explore and @path are the labels of the property to set.</p>

<pre>   @path = split /\./,  q{resolver.defaults.usevc};
</pre> <h2>PROFILE PROPERTIES</h2>
<p>Each property has a name and is either set or unset. If it is set it has a value that is valid for that specific property. Here is a listing of all the properties and their respective sets of valid values.</p> <h3>resolver.defaults.retrans</h3>
<p>An integer between 1 and 255 inclusive. The number of seconds between retries. Default 3.</p> <h3>resolver.defaults.retry</h3>
<p>An integer between 1 and 255 inclusive. The number of times a query is sent before we give up. Default 2.</p> <h3>resolver.defaults.fallback</h3>
<p>A boolean. If true, UDP queries that get responses with the &quot;TC&quot; flag set will be automatically resent over TCP or using EDNS. Default true.</p>
<p>In ldns-1.7.0 (NLnet Labs), in case of truncated answer when UDP is used, the same query is resent with EDNS0 and TCP (if needed). If you want the original answer (with TC bit set) and avoid this kind of replay, set this flag to false.</p> <h3>resolver.source4</h3>
<p>A string representation of an IPv4 address or the empty string. The source address all resolver objects should use when sending queries over IPv4.</p>
<p>If set to &quot;&quot; (empty string), the OS default IPv4 address is used.</p>
<p>Default: &quot;&quot; (empty string).</p> <h3>resolver.source6</h3>
<p>A string representation of an IPv6 address or the empty string. The source address all resolver objects should use when sending queries over IPv6.</p>
<p>If set to &quot;&quot; (empty string), the OS default IPv6 address is used.</p>
<p>Default: &quot;&quot; (empty string).</p> <h3>resolver.defaults.igntc</h3>
<p>A boolean. Default false. Ignored. Deprecated and planned for removal in v2026.1. Remove it from your profile file.</p> <h3>resolver.defaults.recurse</h3>
<p>A boolean. Default false. Ignored. Deprecated and planned for removal in v2026.1. Remove it from your profile file.</p> <h3>resolver.defaults.usevc</h3>
<p>A boolean. Default false. Ignored. Deprecated and planned for removal in v2026.1. Remove it from your profile file.</p> <h3>net.ipv4</h3>
<p>A boolean. If true, resolver objects are allowed to send queries over IPv4. Default true.</p> <h3>net.ipv6</h3>
<p>A boolean. If true, resolver objects are allowed to send queries over IPv6. Default true.</p> <h3>no_network</h3>
<p>A boolean. If true, network traffic is forbidden. Default false.</p>
<p>Use when you want to be sure that any data is only taken from a preloaded cache.</p> <h3>asn_db.style</h3>
<p>A string that is either &quot;Cymru&quot; or &quot;RIPE&quot; (case-insensitive).</p>
<p>Defines which service will be used for AS lookup zones.</p>
<p>Default &quot;Cymru&quot;.</p> <h3>asn_db.sources</h3>
<p>A hash of arrayrefs of strings. The currently supported keys are &quot;Cymru&quot; or &quot;RIPE&quot; (case-insensitive).</p>
<p>For &quot;Cymru&quot;, the strings are domain names. For &quot;RIPE&quot;, they are WHOIS servers. Normally only the first item in the list will be used, the rest are backups in case the previous ones didn't work.</p>
<p>Default &quot;{Cymru: [ &quot;asnlookup.zonemaster.net&quot;, &quot;asn.cymru.com&quot; ], RIPE: [ &quot;riswhois.ripe.net&quot; ]}&quot;.</p> <h3>cache</h3>
<p>A hash of hashes. The currently supported key is &quot;redis&quot;. Default &quot;{}&quot;.</p>
<p><i>redis</i></p>
<p>A hashref. The currently supported keys are &quot;server&quot; and &quot;expire&quot;.</p>
<p>Specifies the address of the Redis server used to perform global caching (&quot;cache.redis.server&quot;) and an optional expire time (&quot;cache.redis.expire&quot;).</p>
<p>&quot;cache.redis.server&quot; must be a string in the form &quot;host:port&quot;. &quot;cache.redis.expire&quot; must be a non-negative integer and defines a time in seconds. Default is 300 seconds.</p> <h3>logfilter</h3>
<p>A complex data structure. Default &quot;{}&quot;.</p>
<p>Specifies the severity level of each tag emitted by a specific module. The intended use is to remove known erroneous results. E.g. if you know that a certain name server is recursive and for some reason should be, you can use this functionality to lower the severity of the complaint about it to a lower level than normal. The &quot;test_levels&quot; item also specifies tag severity level, but with coarser granularity and lower precedence.</p>
<p>The data under the &quot;logfilter&quot; key should be structured like this:</p>

<pre>   Module
      Tag
         Array of exceptions
             &quot;when&quot;
                Hash with conditions
             &quot;set&quot;
                Severity level to set if all conditions match
</pre>
<p>The hash with conditions should have keys matching the attributes of the log entry that's being filtered (check the translation files to see what they are). The values for the keys should be either a single value that the attribute should be, or an array of values any one of which the attribute should be.</p>
<p>A complete logfilter structure might look like this:</p>

<pre>    {
      &quot;A_MODULE&quot;: {
        &quot;SOME_TAG&quot;: [
          {
            &quot;when&quot;: {
              &quot;count&quot;: 1,
              &quot;type&quot;: [
                &quot;this&quot;,
                &quot;or&quot;
              ]
            },
            &quot;set&quot;: &quot;INFO&quot;
          },
          {
            &quot;when&quot;: {
              &quot;count&quot;: 128,
              &quot;type&quot;: [
                &quot;that&quot;
              ]
            },
            &quot;set&quot;: &quot;INFO&quot;
          }
        ]
      },
      &quot;ANOTHER_MODULE&quot;: {
        &quot;OTHER_TAG&quot;: [
          {
            &quot;when&quot;: {
              &quot;bananas&quot;: 0
            },
            &quot;set&quot;: &quot;WARNING&quot;
          }
        ]
      }
    }
</pre>
<p>This would set the severity level to &quot;INFO&quot; for any &quot;A_MODULE:SOME_TAG&quot; messages that had a &quot;count&quot; attribute set to 1 and a &quot;type&quot; attribute set to either &quot;this&quot; or &quot;or&quot;. This also would set the level to &quot;INFO&quot; for any &quot;A_MODULE:SOME_TAG&quot; messages that had a &quot;count&quot; attribute set to 128 and a &quot;type&quot; attribute set to &quot;that&quot;. And this would set the level to &quot;WARNING&quot; for any &quot;ANOTHER_MODULE:OTHER_TAG&quot; messages that had a &quot;bananas&quot; attribute set to 0.</p> <h3>test_levels</h3>
<p>A complex data structure.</p>
<p>Specifies the severity level of each tag emitted by a specific module. The &quot;logfilter&quot; item also specifies tag severity level, but with finer granularity and higher precedence.</p>
<p>At the top level of this data structure are two levels of nested hashrefs. The keys of the top level hash are names of test implementation modules (without the &quot;Zonemaster::Engine::Test::&quot; prefix). The keys of the second level hashes are tags that the respective modules emit. The values of the second level hashes are mapped to severity levels.</p>
<p>The various test case specifications define the default severity level for some of the messages. These specifications are the only authoritative documents on the default severity level for the various messages. For messages not defined in any of these specifications you can use the following command to query the default severity level directly from the actual default profile.</p>
<p>```sh perl -MZonemaster::Engine::Test -E 'say Zonemaster::Engine::Profile-&gt;default-&gt;to_json' | jq -S .test_levels ```</p>
<p>For messages neither defined in test specifications, nor listed in the default profile, the default severity level is &quot;DEBUG&quot;.</p>
<p><i>Note:</i> Sometimes multiple test cases within the same test module define messages for the same tag. When they do, it is imperative that all test cases define the same severity level for the tag.</p> <h3>test_cases</h3>
<p>An arrayref of names of implemented test cases (in all lower-case) as listed in the test case specifications &lt;https://github.com/zonemaster/zonemaster/tree/master/docs/specifications/tests/ImplementedTestCases.md&gt;. Default is an arrayref listing all the test cases.</p>
<p>Specifies which test cases can be run by the testing suite.</p> <h3>test_cases_vars.dnssec04.REMAINING_SHORT</h3>
<p>A positive integer value. Recommended lower bound for signatures' remaining validity time (in seconds) in test case DNSSEC04. Related to the REMAINING_SHORT message tag from this test case. Default 43200 (12 hours in seconds).</p> <h3>test_cases_vars.dnssec04.REMAINING_LONG</h3>
<p>A positive integer value. Recommended upper bound for signatures' remaining validity time (in seconds) in test case DNSSEC04. Related to the REMAINING_LONG message tag from this test case. Default 15552000 (180 days in seconds).</p> <h3>test_cases_vars.dnssec04.DURATION_LONG</h3>
<p>A positive integer value. Recommended upper bound for signatures' lifetime (in seconds) in the test case DNSSEC04. Related to the DURATION_LONG message tag from this test case. Default 15552000 (180 days in seconds).</p> <h3>test_cases_vars.zone02.SOA_REFRESH_MINIMUM_VALUE</h3>
<p>A positive integer value. Recommended lower bound for SOA refresh values (in seconds) in test case ZONE02. Related to the REFRESH_MINIMUM_VALUE_LOWER message tag from this test case. Default 14400 (4 hours in seconds).</p> <h3>test_cases_vars.zone04.SOA_RETRY_MINIMUM_VALUE</h3>
<p>A positive integer value. Recommended lower bound for SOA retry values (in seconds) in test case ZONE04. Related to the RETRY_MINIMUM_VALUE_LOWER message tag from this test case. Default 3600 (1 hour in seconds).</p> <h3>test_cases_vars.zone05.SOA_EXPIRE_MINIMUM_VALUE</h3>
<p>A positive integer value. Recommended lower bound for SOA expire values (in seconds) in test case ZONE05. Related to the EXPIRE_MINIMUM_VALUE_LOWER message tag from this test case. Default 604800 (1 week in seconds).</p> <h3>test_cases_vars.zone06.SOA_DEFAULT_TTL_MINIMUM_VALUE</h3>
<p>A positive integer value. Recommended lower bound for SOA minimum values (in seconds) in test case ZONE06. Related to the SOA_DEFAULT_TTL_MAXIMUM_VALUE_LOWER message tag from this test case. Default 300 (5 minutes in seconds).</p> <h3>test_cases_vars.zone06.SOA_DEFAULT_TTL_MAXIMUM_VALUE</h3>
<p>A positive integer value. Recommended upper bound for SOA minimum values (in seconds) in test case ZONE06. Related to the SOA_DEFAULT_TTL_MAXIMUM_VALUE_HIGHER message tag from this test case. Default 86400 (1 day in seconds).</p> <h2>REPRESENTATIONS</h2> <h3>JSON REPRESENTATION</h3>
<p>Property names in &quot;PROFILE PROPERTIES&quot; section correspond to paths in a datastructure of nested JSON objects. Property values are stored at their respective paths. Paths are formed from property names by splitting them at dot characters (U+002E). The left-most path component corresponds to a key in the top-most JSON object. Properties with unset values are omitted in the JSON representation.</p>
<p>For a complete example, refer to the file located by dist_file( &quot;Zonemaster-Engine&quot;, &quot;default.profile&quot; ). A profile with the only two properties set, &quot;net.ipv4&quot; = true and &quot;net.ipv6&quot; = true has this JSON representation:</p>

<pre>    {
        &quot;net&quot;: {
            &quot;ipv4&quot;: true,
            &quot;ipv6&quot;: true
        }
    }
</pre> <h3>YAML REPRESENTATION</h3>
<p>Similar to the &quot;JSON REPRESENTATION&quot; but uses a YAML format.</p>
