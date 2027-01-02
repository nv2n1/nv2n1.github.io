---
title: "Zonemaster::Engine::Validation(3)"
name: "zonemaster-engine-validation"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-validation/"
description: "Zonemaster::Engine::Validation – validation functions for other Zonemaster modules"
---

<p>Zonemaster::Engine::Validation – validation functions for other Zonemaster modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Zonemaster::Engine::Validation qw( validate_ipv4 validate_ipv6 );
    my $ip_is_valid = validate_ipv4( $ip_address );</code></pre><h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt>validate_ipv4</dt> 
<dd> <pre>    my $ip_is_valid = validate_ipv4( $ip_address );
    </pre> <p>Checks if the given IP address is a valid IPv4 address.</p> <p>Takes a string (IP address).</p> <p>Returns a boolean.</p> </dd> 
<dt>validate_ipv6</dt> 
<dd> <pre>    my $ip_is_valid = validate_ipv6( $ip_address );
    </pre> <p>Checks if the given IP address is a valid IPv6 address.</p> <p>Takes a string (IP address).</p> <p>Returns a boolean.</p> </dd>
</dl>
