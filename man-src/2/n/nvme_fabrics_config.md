---
title: "nvme_fabrics_config(2)"
name: "nvme_fabrics_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fabrics_config/"
description: "struct nvme_fabrics_config – Defines all linux nvme fabrics initiator options"
---

<p>struct nvme_fabrics_config – Defines all linux nvme fabrics initiator options</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fabrics_config {
char *host_traddr;
char *host_iface;
int queue_size;
int nr_io_queues;
int reconnect_delay;
int ctrl_loss_tmo;
int fast_io_fail_tmo;
int keep_alive_tmo;
int nr_write_queues;
int nr_poll_queues;
int tos;
long keyring;
long tls_key;
long tls_configured_key;
bool duplicate_connect;
bool disable_sqflow;
bool hdr_digest;
bool data_digest;
bool tls;
bool concat;
};</code></pre><h2>Members</h2>
<dl> 
<dt>host_traddr</dt> 
<dd>Host transport address</dd> 
<dt>host_iface</dt> 
<dd>Host interface name</dd> 
<dt>queue_size</dt> 
<dd>Number of IO queue entries</dd> 
<dt>nr_io_queues</dt> 
<dd>Number of controller IO queues to establish</dd> 
<dt>reconnect_delay</dt> 
<dd>Time between two consecutive reconnect attempts.</dd> 
<dt>ctrl_loss_tmo</dt> 
<dd>Override the default controller reconnect attempt timeout in seconds</dd> 
<dt>fast_io_fail_tmo</dt> 
<dd>Set the fast I/O fail timeout in seconds.</dd> 
<dt>keep_alive_tmo</dt> 
<dd>Override the default keep-alive-timeout to this value in seconds</dd> 
<dt>nr_write_queues</dt> 
<dd>Number of queues to use for exclusively for writing</dd> 
<dt>nr_poll_queues</dt> 
<dd>Number of queues to reserve for polling completions</dd> 
<dt>tos</dt> 
<dd>Type of service</dd> 
<dt>keyring</dt> 
<dd>Keyring to store and lookup keys</dd> 
<dt>tls_key</dt> 
<dd>TLS PSK for the connection</dd> 
<dt>tls_configured_key</dt> 
<dd>TLS PSK for connect command for the connection</dd> 
<dt>duplicate_connect</dt> 
<dd>Allow multiple connections to the same target</dd> 
<dt>disable_sqflow</dt> 
<dd>Disable controller sq flow control</dd> 
<dt>hdr_digest</dt> 
<dd>Generate/verify header digest (TCP)</dd> 
<dt>data_digest</dt> 
<dd>Generate/verify data digest (TCP)</dd> 
<dt>tls</dt> 
<dd>Start TLS on the connection (TCP)</dd> 
<dt>concat</dt> 
<dd>Enable secure concatenation (TCP)</dd>
</dl>
