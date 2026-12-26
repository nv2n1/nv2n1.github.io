---

title: "docker-network-inspect(1)"
name: "docker-network-inspect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-network-inspect/"
description: "docker-network-inspect – Display detailed information on one or more networks"
---

<p>docker-network-inspect – Display detailed information on one or more networks</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker network inspect [OPTIONS] NETWORK [NETWORK...]</code></pre><h2>DESCRIPTION</h2>
<p>Returns information about one or more networks. By default, this command renders all results in a JSON object. For example, if you connect two containers to the default <b>bridge</b> network:</p>

<pre>$ sudo docker run -itd --name=container1 busybox
f2870c98fd504370fb86e59f32cd0753b1ac9b69b7d80566ffc7192a82b3ed27
$ sudo docker run -itd --name=container2 busybox
bda12f8922785d1f160be70736f26c1e331ab8aaf8ed8d56728508f2e2fd4727
</pre>

<p>The <b>network inspect</b> command shows the containers, by id, in its results. You can specify an alternate format to execute a given template for each result. Go's text/template ⟨https://pkg.go.dev/text/template⟩ package describes all the details of the format.</p>

<pre>$ sudo docker network inspect bridge
[
    {
        &quot;Name&quot;: &quot;bridge&quot;,
        &quot;Id&quot;: &quot;b2b1a2cba717161d984383fd68218cf70bbbd17d328496885f7c921333228b0f&quot;,
        &quot;Scope&quot;: &quot;local&quot;,
        &quot;Driver&quot;: &quot;bridge&quot;,
        &quot;IPAM&quot;: {
            &quot;Driver&quot;: &quot;default&quot;,
            &quot;Config&quot;: [
                {
                    &quot;Subnet&quot;: &quot;172.17.42.1/16&quot;,
                    &quot;Gateway&quot;: &quot;172.17.42.1&quot;
                }
            ]
        },
        &quot;Internal&quot;: false,
        &quot;Ingress&quot;: false,
        &quot;Containers&quot;: {
            &quot;bda12f8922785d1f160be70736f26c1e331ab8aaf8ed8d56728508f2e2fd4727&quot;: {
                &quot;Name&quot;: &quot;container2&quot;,
                &quot;EndpointID&quot;: &quot;0aebb8fcd2b282abe1365979536f21ee4ceaf3ed56177c628eae9f706e00e019&quot;,
                &quot;MacAddress&quot;: &quot;02:42:ac:11:00:02&quot;,
                &quot;IPv4Address&quot;: &quot;172.17.0.2/16&quot;,
                &quot;IPv6Address&quot;: &quot;&quot;
            },
            &quot;f2870c98fd504370fb86e59f32cd0753b1ac9b69b7d80566ffc7192a82b3ed27&quot;: {
                &quot;Name&quot;: &quot;container1&quot;,
                &quot;EndpointID&quot;: &quot;a00676d9c91a96bbe5bcfb34f705387a33d7cc365bac1a29e4e9728df92d10ad&quot;,
                &quot;MacAddress&quot;: &quot;02:42:ac:11:00:01&quot;,
                &quot;IPv4Address&quot;: &quot;172.17.0.1/16&quot;,
                &quot;IPv6Address&quot;: &quot;&quot;
            }
        },
        &quot;Options&quot;: {
            &quot;com.docker.network.bridge.default_bridge&quot;: &quot;true&quot;,
            &quot;com.docker.network.bridge.enable_icc&quot;: &quot;true&quot;,
            &quot;com.docker.network.bridge.enable_ip_masquerade&quot;: &quot;true&quot;,
            &quot;com.docker.network.bridge.host_binding_ipv4&quot;: &quot;0.0.0.0&quot;,
            &quot;com.docker.network.bridge.name&quot;: &quot;docker0&quot;,
            &quot;com.docker.network.driver.mtu&quot;: &quot;1500&quot;
        }
    }
]
</pre>

<p>Returns the information about the user-defined network:</p>

<pre>$ docker network create simple-network
69568e6336d8c96bbf57869030919f7c69524f71183b44d80948bd3927c87f6a
$ docker network inspect simple-network
[
    {
        &quot;Name&quot;: &quot;simple-network&quot;,
        &quot;Id&quot;: &quot;69568e6336d8c96bbf57869030919f7c69524f71183b44d80948bd3927c87f6a&quot;,
        &quot;Scope&quot;: &quot;local&quot;,
        &quot;Driver&quot;: &quot;bridge&quot;,
        &quot;IPAM&quot;: {
            &quot;Driver&quot;: &quot;default&quot;,
            &quot;Config&quot;: [
                {
                    &quot;Subnet&quot;: &quot;172.22.0.0/16&quot;,
                    &quot;Gateway&quot;: &quot;172.22.0.1&quot;
                }
            ]
        },
        &quot;Containers&quot;: {},
        &quot;Options&quot;: {}
    }
]
</pre>

<p><b>docker network inspect --verbose</b> for swarm mode overlay networks shows service-specific details such as the service's VIP and port mappings. It also shows IPs of service tasks, and the IPs of the nodes where the tasks are running.</p>

<p>Following is an example output for an overlay network <b>ov1</b> that has one service <b>s1</b> attached to. service <b>s1</b> in this case has three replicas.</p>

<pre>$ docker network inspect --verbose ov1
[
    {
        &quot;Name&quot;: &quot;ov1&quot;,
        &quot;Id&quot;: &quot;ybmyjvao9vtzy3oorxbssj13b&quot;,
        &quot;Created&quot;: &quot;2017-03-13T17:04:39.776106792Z&quot;,
        &quot;Scope&quot;: &quot;swarm&quot;,
        &quot;Driver&quot;: &quot;overlay&quot;,
        &quot;EnableIPv6&quot;: false,
        &quot;IPAM&quot;: {
            &quot;Driver&quot;: &quot;default&quot;,
            &quot;Options&quot;: null,
            &quot;Config&quot;: [
                {
                    &quot;Subnet&quot;: &quot;10.0.0.0/24&quot;,
                    &quot;Gateway&quot;: &quot;10.0.0.1&quot;
                }
            ]
        },
        &quot;Internal&quot;: false,
        &quot;Attachable&quot;: false,
        &quot;Ingress&quot;: false,
        &quot;Containers&quot;: {
            &quot;020403bd88a15f60747fd25d1ad5fa1272eb740e8a97fc547d8ad07b2f721c5e&quot;: {
                &quot;Name&quot;: &quot;s1.1.pjn2ik0sfgkfzed3h0s00gs9o&quot;,
                &quot;EndpointID&quot;: &quot;ad16946f416562d658f3bb30b9830d73ad91ccf6feae44411269cd0ff674714e&quot;,
                &quot;MacAddress&quot;: &quot;02:42:0a:00:00:04&quot;,
                &quot;IPv4Address&quot;: &quot;10.0.0.4/24&quot;,
                &quot;IPv6Address&quot;: &quot;&quot;
            }
        },
        &quot;Options&quot;: {
            &quot;com.docker.network.driver.overlay.vxlanid_list&quot;: &quot;4097&quot;
        },
        &quot;Labels&quot;: {},
        &quot;Peers&quot;: [
            {
                &quot;Name&quot;: &quot;net-3-5d3cfd30a58c&quot;,
                &quot;IP&quot;: &quot;192.168.33.13&quot;
            },
            {
                &quot;Name&quot;: &quot;net-1-6ecbc0040a73&quot;,
                &quot;IP&quot;: &quot;192.168.33.11&quot;
            },
            {
                &quot;Name&quot;: &quot;net-2-fb80208efd75&quot;,
                &quot;IP&quot;: &quot;192.168.33.12&quot;
            }
        ],
        &quot;Services&quot;: {
            &quot;s1&quot;: {
                &quot;VIP&quot;: &quot;10.0.0.2&quot;,
                &quot;Ports&quot;: [],
                &quot;LocalLBIndex&quot;: 257,
                &quot;Tasks&quot;: [
                    {
                        &quot;Name&quot;: &quot;s1.2.q4hcq2aiiml25ubtrtg4q1txt&quot;,
                        &quot;EndpointID&quot;: &quot;040879b027e55fb658e8b60ae3b87c6cdac7d291e86a190a3b5ac6567b26511a&quot;,
                        &quot;EndpointIP&quot;: &quot;10.0.0.5&quot;,
                        &quot;Info&quot;: {
                            &quot;Host IP&quot;: &quot;192.168.33.11&quot;
                        }
                    },
                    {
                        &quot;Name&quot;: &quot;s1.3.yawl4cgkp7imkfx469kn9j6lm&quot;,
                        &quot;EndpointID&quot;: &quot;106edff9f120efe44068b834e1cddb5b39dd4a3af70211378b2f7a9e562bbad8&quot;,
                        &quot;EndpointIP&quot;: &quot;10.0.0.3&quot;,
                        &quot;Info&quot;: {
                            &quot;Host IP&quot;: &quot;192.168.33.12&quot;
                        }
                    },
                    {
                        &quot;Name&quot;: &quot;s1.1.pjn2ik0sfgkfzed3h0s00gs9o&quot;,
                        &quot;EndpointID&quot;: &quot;ad16946f416562d658f3bb30b9830d73ad91ccf6feae44411269cd0ff674714e&quot;,
                        &quot;EndpointIP&quot;: &quot;10.0.0.4&quot;,
                        &quot;Info&quot;: {
                            &quot;Host IP&quot;: &quot;192.168.33.13&quot;
                        }
                    }
                ]
            }
        }
    }
]
</pre>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--format</b>=&quot;&quot; 	Format output using a custom template: 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-v</b>, <b>--verbose</b>[=false] 	Verbose output for diagnostics</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-network/">docker-network</a>(1)</b></p>
