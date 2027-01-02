---
title: "rtapi_pci(3)"
name: "rtapi_pci"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_pci/"
description: "rtapi_pci.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_pci.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_pci.h&gt;</p>
<p>struct rtapi_pci_device_id { ... };</p>
<p>struct rtapi_pci_resource { ... };</p>
<p>struct rtapi_pci_dev { ... };</p>
<p>struct rtapi_pci_driver { ... };</p>
<p>const char *rtapi_pci_name(const struct rtapi_pci_dev *pdev);</p>
<p>int rtapi_pci_enable_device(struct rtapi_pci_dev *dev);</p>
<p>void rtapi__iomem *rtapi_pci_ioremap_bar(struct rtapi_pci_dev *pdev, int bar);</p>
<p>int rtapi_pci_register_driver(struct rtapi_pci_driver *driver);</p>
<p>void rtapi_pci_unregister_driver(struct rtapi_pci_driver *driver);</p>
<p>int rtapi_pci_enable_device(struct rtapi_pci_dev *dev);</p>
<p>int rtapi_pci_disable_device(struct rtapi_pci_dev *dev);</p>
<p>#define rtapi_pci_resource_start(dev, bar) ...</p>
<p>#define rtapi_pci_resource_end(dev, bar) ...</p>
<p>#define rtapi_pci_resource_flags(dev, bar) ...</p>
<p>#define rtapi_pci_resource_len(dev,bar) ....</p>
<p>void rtapi_pci_set_drvdata(struct rtapi_pci_dev *pdev, void *data)</p>
<p>void rtapi_pci_set_drvdata(struct rtapi_pci_dev *pdev, void *data)</p>
<p>void rtapi_iounmap(volatile void *addr);</p>
<p>struct rtapi_pci;</p>

 <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_pci_register always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>Typically, these functions may be called from realtime init/cleanup code.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
