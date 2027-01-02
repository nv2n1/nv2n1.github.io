---
title: "org.nvmexpress.staf(5)"
name: "org-nvmexpress-staf"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-nvmexpress-staf/"
description: "org.nvmexpress.staf – DBus interface"
---

<p>org.nvmexpress.staf – DBus interface</p> <h2>METHODS</h2>
<pre>list_controllers  (IN  b      detailed,
                   OUT aa{ss} controller_list);
get_log_pages     (IN  s      transport,
                   IN  s      traddr,
                   IN  s      trsvcid,
                   IN  s      subsysnqn,
                   IN  s      host_traddr,
                   IN  s      host_iface,
                   IN  s      host_nqn,
                   OUT aa{ss} log_pages);
get_all_log_pages (IN  b      detailed,
                   OUT s      log_pages_json);</pre> <h2>SIGNALS</h2> <pre>log_pages_changed (s transport,
                   s traddr,
                   s trsvcid,
                   s subsysnqn,
                   s host_traddr,
                   s host_iface,
                   s host_nqn,
                   s device);
dc_removed        ();</pre>  <h2>METHOD DETAILS</h2> <h3>The list_controllers() method</h3> <pre>list_controllers (IN  b      detailed,
                  OUT aa{ss} controller_list);</pre> <p>IN b <i>detailed</i>:</p>  <p>OUT aa{ss} <i>controller_list</i>:</p>  <h3>The get_log_pages() method</h3> <pre>get_log_pages (IN  s      transport,
               IN  s      traddr,
               IN  s      trsvcid,
               IN  s      subsysnqn,
               IN  s      host_traddr,
               IN  s      host_iface,
               IN  s      host_nqn,
               OUT aa{ss} log_pages);</pre> <p>IN s <i>transport</i>:</p>  <p>IN s <i>traddr</i>:</p>  <p>IN s <i>trsvcid</i>:</p>  <p>IN s <i>subsysnqn</i>:</p>  <p>IN s <i>host_traddr</i>:</p>  <p>IN s <i>host_iface</i>:</p>  <p>IN s <i>host_nqn</i>:</p>  <p>OUT aa{ss} <i>log_pages</i>:</p>  <h3>The get_all_log_pages() method</h3> <pre>get_all_log_pages (IN  b detailed,
                   OUT s log_pages_json);</pre> <p>IN b <i>detailed</i>:</p>  <p>OUT s <i>log_pages_json</i>:</p>  <h2>SIGNAL DETAILS</h2> <h3>The log_pages_changed&quot; signal&quot;</h3> <pre>log_pages_changed (s transport,
                   s traddr,
                   s trsvcid,
                   s subsysnqn,
                   s host_traddr,
                   s host_iface,
                   s host_nqn,
                   s device);</pre> <p>s <i>transport</i>:</p>  <p>s <i>traddr</i>:</p>  <p>s <i>trsvcid</i>:</p>  <p>s <i>subsysnqn</i>:</p>  <p>s <i>host_traddr</i>:</p>  <p>s <i>host_iface</i>:</p>  <p>s <i>host_nqn</i>:</p>  <p>s <i>device</i>:</p>  <h3>The dc_removed&quot; signal&quot;</h3> <pre>dc_removed ();</pre>
