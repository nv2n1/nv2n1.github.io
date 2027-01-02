---
title: "traced(8)"
name: "traced"
section: "8"
letter: "t"
url: "/docs/linux/man/8-traced/"
description: "traced – The Perfetto Tracing Service"
---

<p>traced – The Perfetto Tracing Service</p> <h2>DESCRIPTION</h2>
<p>traced is the central daemon in Perfetto’s service-based architecture. It acts as the grand central station for all tracing activity on the system, mediating interactions between entities that want to record data (Producers) and entities that want to control and read traces (Consumers).</p>
<p>In a typical system-wide tracing setup (like on Android or Linux), traced runs as a long-lived background daemon, often started at system boot.</p> <h2>Architecture</h2>
<p>Perfetto’s architecture is designed for security and robustness, with traced at its core. The model consists of three main components:</p>
<ul> <li><b>Consumers:</b> Trusted clients that configure and initiate tracing sessions. The perfetto command-line tool is a common example of a consumer.</li> <li><b>Service (</b><b>traced</b><b>):</b> The central daemon that manages tracing sessions, buffers, and the registry of data sources.</li> <li><b>Producers:</b> Untrusted clients that produce trace data. Producers advertise their available data sources to traced. A key example of a producer is traced_probes, which provides a wide range of system-level data sources.</li>
</ul>
<p>This decoupled architecture allows for multiple, independent producers and consumers to interact with the tracing system simultaneously without interfering with each other.</p> <h2>Core Responsibilities</h2>
<p>traced itself does not generate trace data. Its primary role is to manage the logistics of one or more tracing sessions:</p>
<ul> <li><b>Session Management</b>: It can handle multiple concurrent tracing sessions, each with its own configuration. It multiplexes these sessions efficiently, ensuring that data from different sessions is kept separate.</li> <li><b>Buffer Management</b>: It owns the central trace buffers where the final trace data is assembled. It is responsible for allocating, managing, and freeing these buffers according to the trace configuration (e.g., ring buffer vs. stop-when-full policies).</li> <li><b>Producer and Data Source Registry</b>: It maintains a registry of all connected Producers and the Data Sources they advertise.</li> <li><b>Config Routing</b>: When a Consumer initiates a trace, it sends a trace config to traced. The service then parses this config and forwards relevant sub-configurations to the appropriate Producers to start their data sources.</li> <li><b>Data Consolidation &amp; Security</b>: It facilitates the secure movement of data from the Producers’ untrusted shared memory pages into its own secure central trace buffers. This isolation prevents a malicious or buggy producer from corrupting the trace data of others.</li>
</ul> <h2>Interaction Model</h2>
<p>Entities interact with traced primarily through two channels:</p>
<dl> 
<dt>1.</dt> 
<dd><b>IPC Channel</b>: Used for relatively low-frequency control signals.</dd>
</dl> <ul> <li><b>Producers</b> use it to register themselves, advertise data sources, and receive start/stop commands.</li> <li><b>Consumers</b> use it to send trace configs, start/stop sessions, and read back the final trace data.</li> <li>On POSIX systems, this is typically a UNIX stream socket.</li>
</ul> <dl> 
<dt>2.</dt> 
<dd><b>Shared Memory</b>: Used for high-frequency, low-overhead data transport.</dd>
</dl> <ul> <li>Each Producer has a dedicated shared memory region shared only with traced.</li> <li>Producers write trace packets into this memory without blocking.</li> <li>traced periodically scans these memory regions and copies valid, completed packets into its central trace buffers.</li>
</ul> <h3>Command-line options</h3>
<p>traced supports the following command-line options:</p>
<ul> <li>--background: Exits immediately and continues running in the background.</li> <li>--version: Prints the version number and exits.</li> <li>--set-socket-permissions &lt;prod_group&gt;:&lt;prod_mode&gt;:&lt;cons_group&gt;:&lt;cons_mode&gt;: Sets the group ownership and permission mode for the producer and consumer sockets. This is important for controlling which users and processes can connect to traced.</li> <li>--enable-relay-endpoint: Enables an endpoint for multi-machine tracing via traced_relay. See Multi-machine recording for the host-side setup.</li>
</ul> <h2>Built-in Producer</h2>
<p>On Android, traced also includes a built-in producer with several key responsibilities:</p>
<ul> <li><b>Metatracing</b>: It provides the perfetto.metatrace data source, which enables tracing of the traced service itself. This is useful for debugging Perfetto and capturing internal statistics, such as clock snapshots and details about connected producers.</li> <li><b>Lazy Service Starting</b>: It can dynamically start other tracing daemons (like heapprofd and traced_perf) on-demand. When a trace configuration requests a data source provided by one of these daemons, the built-in producer ensures the corresponding service is started. It also stops the service after a delay once it’s no longer needed.</li> <li><b>System-level Integrations</b>: It handles various other integrations with the Android platform, such as managing counters for out-of-memory heap profiling sessions and controlling system properties to enable tracing in graphics components.</li>
</ul> <h2>Security</h2>
<p>The service-based architecture is designed with security in mind. Producers are untrusted and isolated from each other and from the central service. The use of UNIX socket permissions allows administrators to control who can connect to the tracing service as a producer or a consumer.</p>
