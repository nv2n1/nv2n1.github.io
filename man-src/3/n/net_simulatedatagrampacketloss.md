---
title: "NET_SimulateDatagramPacketLoss(3)"
name: "net_simulatedatagrampacketloss"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_simulatedatagrampacketloss/"
description: "NET_SimulateDatagramPacketLoss – Enable simulated datagram socket failures."
---

<p>NET_SimulateDatagramPacketLoss – Enable simulated datagram socket failures.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_SimulateDatagramPacketLoss(NET_DatagramSocket *sock, int percent_loss);</code></pre><h2>DESCRIPTION</h2>
<p>Often times, testing a networked app on your development machine--which might have a wired connection to a fast, reliable network service--won't expose bugs that happen when networks intermittently fail in the real world, when the wifi is flakey and firewalls get in the way.</p>
<p>This function allows you to tell the library to pretend that some percentage of datagram socket data transmission will fail.</p>
<p>The library will randomly lose packets (both incoming and outgoing) at an average matching <b>percent_loss</b>. Setting this to zero (the default) will disable the simulation. Setting to 100 means _everything_ fails unconditionally and no further data will get through. At what percent the system merely borders on unusable is left as an exercise to the app developer.</p>
<p>This is intended for debugging purposes, to simulate real-world conditions that are various degrees of terrible. You probably should _not_ call this in production code, where you'll likely see real failures anyhow.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>The socket to set a failure rate on.</dd> 
<dt><i>percent_loss</i></dt> 
<dd>A number between 0 and 100. Higher means more failures. Zero to disable.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
