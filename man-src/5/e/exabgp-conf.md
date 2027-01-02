---
title: "exabgp.conf(5)"
name: "exabgp-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-exabgp-conf/"
description: "exabgp.conf – Configuration file controlling the BGP configuration for exabgp(1)."
---

<p><code>exabgp.conf</code> – Configuration file controlling the BGP configuration for exabgp(1).</p> <h2>DESCRIPTION</h2>
<p><code>exabgp.conf</code> specifies the BGP neighbor configuration for exabgp.</p> <h3>CONFIGURATION FILE SYNTAX</h3> <pre>template {
    neighbor &lt;template-name&gt; {
        &lt;neighbor-configuration&gt;;
        // Suitable for setting common attributes
        // shared by more than one actual neighbor.

        // Can use basically any of the attributes
	// in the below neighbor configuration
    }
}

// Most attributes / settings are optional

neighbor &lt;ip-address&gt; {
    description &lt;text&gt;;
    inherit &lt;template-name&gt;; // from previously defined template

    router-id &lt;router-id&gt;;
    host-name &lt;hostname&gt;;
    domain-name &lt;domain-name&gt;;

    local-address &lt;ip-address&gt;;
    local-as &lt;asn&gt;;
    peer-as &lt;asn&gt;;
    hold-time &lt;seconds&gt;;
    rate-limit &lt;enable | disable&gt;;
    manual-eor &lt;truthvalue&gt;;

    passive &lt;truthvalue&gt;;
    listen &lt;ip-address&gt;;

    group-updates &lt;truthvalue&gt;;
    auto-flush &lt;truthvalue&gt;;
    adj-rib-in &lt;truthvalue&gt;;
    adj-rib-out &lt;truthvalue&gt;;

    md5-password &lt;md5-secret&gt;;
    md5-base64 &lt;auto | true | false&gt;;
    md5-ip &lt;ip-address&gt;;

    capability {
        add-path &lt;disable | send | receive | send/receive&gt;;
        asn4 &lt;enable | disable&gt;;
        graceful-restart &lt;time-in-seconds&gt;;
        multi-session &lt;enable | disable&gt;;
        operational &lt;enable | disable&gt;;
        route-refresh &lt;enable | disable&gt;;
        extended-message &lt;enable | disable&gt;;
    }

    family {
        all; // default, or a list of the below
        minimal; // use AFI/SAFI required to announce routes in config
        ipv4 unicast;
        ipv4 multicast;
        ipv4 nlri-mpls;
        ipv4 mpls-vpn;
        ipv4 flow;
        ipv4 flow-vpn;
        ipv6 unicast;
        ipv6 flow;
        ipv6 flow-vpn;
    }

    nexthop {
        ipv4 unicast ipv6;
        ipv4 multicast ipv6;
        ipv4 mpls-vpn ipv6;
        ipv4 nlri-mpls ipv6;
        ipv6 unicast ipv4;
        ipv6 multicast ipv4;
        ipv6 mpls-vpn ipv4;
        ipv6 nlri-mpls ipv4;
    }

    add-path {
        ipv4 unicast;
        ipv4 multicast;
        ipv4 nlri-mpls;
        ipv4 mpls-vpn;
        ipv4 flow;
        ipv4 flow-vpn;
        ipv6 unicast;
        ipv6 flow;
        ipv6 flow-vpn;
    }

    api {
        processes [ &lt;process-name-list&gt; ];
    }

    static {
        route &lt;ip-address&gt;/&lt;prefixlength&gt; {
          next-hop &lt;ip-address&gt;; // only mandatory attribute
          origin ( IGP | EGP | INCOMPLETE );
          as-path [ &lt;as-sequence-asn&gt; | ( &lt;as-set ) ];
          as-sequence;
          med &lt;med&gt;;
          aigp &lt;aigp&gt;;
          local-preference &lt;preference&gt;;
          atomic-aggregate;
          aggregator &lt;asn&gt;:&lt;ip-address&gt;;
          path-information &lt;ip-address&gt;;
          community ( &lt;community&gt; | [ &lt;community&gt; &lt;community&gt; ... ] );
          large-community ( &lt;large-community&gt; | [ &lt;large-community&gt; ... ] );
          originator-id &lt;ip-address&gt;;
          cluster-list ( &lt;ip-address&gt; | [ &lt;ip-address&gt; &lt;ip-address&gt; ... ] );
          extended-community ( &lt;extended-community&gt; |
                               [ &lt;extended-community&gt; ... ] );
          split /&lt;prefixlength&gt;;
          label ( &lt;label&gt; | [ &lt;label&gt; &lt;label&gt; ... ] );
          rd  &lt;route-distinguisher&gt;;
          watchdog &lt;watchdog-name&gt;;
          bgp-prefix-sid ( [&lt;label-index-value&gt;] |
             [ &lt;label-index-value&gt;, [ ( &lt;srgb-base_1&gt;,&lt;srgb-range_1&gt; ), ... ] ]);
          withdraw;
        }
        // or alternatively
        route &lt;ip-address&gt;/&lt;prefixlength&gt; &lt;attribute-sequence&gt;;
        // where &lt;attribute-sequence&gt; is a sequence of
        // any of the attributes above
    }

    flow {
        route &lt;route-name&gt; {
            rd &lt;route-distinguisher&gt;;
            next-hop &lt;ip-address&gt;; // for redirect-to-nexthop
            match {
                // one or more match terms
                source &lt;ip-address&gt;/&lt;prefixlength&gt;;
                destination &lt;ip-address&gt;/&lt;prefixlength&gt;;
                port &lt;portnumber&gt;;
                source-port &lt;portnumber&gt;;
                destination-port &lt;portnumber-expression&gt;;
                protocol [ udp | tcp ]; // IPv4 only
                next-header [ udp | tcp ]; // IPv6 only
                tcp-flags [ fin | syn | rst | push | ack | urg | ece | cwr | ns ];
                icmp-type [ echo-reply | echo-request | info-reply |
                            info-request | mask-reply | mask-request |
                            parameter-problem | redirect | router-advertisment |
                            router-solicit | source-quench | time-exceeded |
                            timestamp | timestamp-reply | unreachable ];
                icmp-code [ communication-prohibited-by-filtering |
                            destination-host-prohibited |
                            destination-host-unknown |
                            destination-network-unknown |
                            fragmentation-needed | host-precedence-violation |
                            ip-header-bad | network-unreachable |
                            network-unreachable-for-tos | port-unreachable |
                            redirect-for-host | redirect-for-network |
                            redirect-for-tos-and-host |
                            redirect-for-tos-and-net |
                            required-option-missing | source-host-isolated |
                            source-route-failed |
                            ttl-eq-zero-during-reassembly |
                            ttl-eq-zero-during-transit ];
                fragment [ dont-fragment | is-fragment |
                           first-fragment | last-fragment ];
                // fragment is IPv4 only, poorly tested
                dscp &lt;dscp-value&gt;;
                traffic-class &lt;traffic-class&gt;;
                packet-length &lt;packet-length-expression&gt;;
                flow-label &lt;flow-label-expression&gt;; // IPv6 only
            }
            then {
                // one action only
                accept;
                discard;
                rate-limit &lt;ratelimit&gt;;
                redirect ( &lt;route-distinguisher&gt; | &lt;ip-address&gt; );
                redirect-to-nexthop; // Ref. next-hop above
                redirect-to-nexthop-ietf &lt;ip-address&gt;;
                copy &lt;ip-address&gt;;
                mark &lt;mark&gt;;
                action ( sample | terminal | sample-terminal );
                community;
                large-community;
                extended-community;
            }
        }
    }

    l2vpn {
        vpls &lt;site-name&gt; {
            endpoint ( &lt;vpls-endpoint&gt; (integer) );
            offset ( &lt;block-offset&gt; (integer) );
            size ( &lt;block-size&gt; (integer) );
            base ( &lt;label-base&gt; (integer) );
            name &lt;route-name&gt;;

            next-hop &lt;ip-address&gt;;
            origin ( IGP | EGP | INCOMPLETE );
            as-path [ &lt;as-sequence-asn&gt; | ( &lt;as-set ) ];
            med &lt;med&gt;;
            local-preference &lt;preference&gt;;

            rd &lt;route-distinguisher&gt;;
            community ( &lt;community&gt; | [ &lt;community&gt; &lt;community&gt; ... ] );
            large-community ( &lt;large-community&gt; |
                            [ &lt;large-community&gt; ... ] );

            originator-id &lt;ip-address&gt;;
            cluster-list [ &lt;ip-address&gt; &lt;ip-address&gt; ... ];
            // l2info: encaps:control-flag:mtu:site-preference
            extended-community ( &lt;extended-community&gt; |
                                 [ &lt;extended-community&gt; ... ] );
            withdraw;
        }
    }
}

process &lt;process-name&gt; {
    run &lt;command&gt;;
    encoding &lt;text | json&gt;;
}

</pre> <p>Please note that multi-line sections really do need to be written as multiple lines: the first one ending in &quot;{&quot;, and ending with a line with a &quot;}&quot; by itself.</p> <h2>SEE ALSO</h2>
<p>exabgp(1).</p> <h2>CAVEATS</h2>
<p>Default values ought to be documented. The functionality and semantics of the process / api ought to be documented. The healthcheck module of exabgp is perhaps deserved of its own man page.</p>
