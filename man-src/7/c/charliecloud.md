---
title: "charliecloud(7)"
name: "charliecloud"
section: "7"
letter: "c"
url: "/docs/linux/man/7-charliecloud/"
description: "charliecloud – Lightweight user-defined software stacks for high-performance computing"
---

<p>charliecloud – Lightweight user-defined software stacks for high-performance computing</p> <h2>WHAT IS CHARLIECLOUD?</h2>
<p>Charliecloud is a lightweight, fully unprivileged, open source container implementation for HPC applications. It can handle the entire container workflow, including building images, pushing/pulling to registries, dealing with accelerators like GPUs.</p>
<p>Charliecloud uses Linux user namespaces to run containers with no privileged operations or daemons and minimal configuration changes on center resources. This simple approach avoids most security risks while maintaining access to the performance and functionality supercomputers already offer.</p>
<p>Charliecloud takes a unique approach to containerization while remaining compatible with the broader container ecosystem where it matters. Notable distinctions include:</p> <ul> <li>A <i>fully</i> unprivileged end-to-end workflow with no root, no sudo, and no setuid/setcap helper programs, and it’s been that way since the beginning. Fully unprivileged run and build were both industry firsts.</li> <li>No security boundaries within Charliecloud; we instead rely on existing, well-tested UNIX principles enforced by the Linux kernel and userland.</li> <li>Clear focus on containerizing HPC applications, without technical or usability overhead of other use cases.</li> <li>Root emulation to enable unprivileged container build based on a simple, novel, zero-consistency seccomp system call filter.</li> <li>A layer-free build cache based on Git rather than union-mount (overlay) filesystems and tarballs.</li> <li>Dockerfiles are parsed with a formal grammar.</li> <li>SquashFS image mounts are managed internally, linking directly with libsquashfuse.</li> <li>Small code base with minimal dependencies.</li> <li>Fully independent from other container implementations, built using a thoughtful approach that balances UNIX traditions with technical novelty.</li> <li>A spirit of openness and public service. For example, all of Charliecloud’s key innovations have been described in open-access papers.</li>
</ul>
<h2>THE “PHILOSOPHY OF CHARLIECLOUD”</h2>
<p>We develop Charliecloud under what we call “the philosophy of Charliecloud”, which is a set of three principles to guide our work, namely:</p> <dl> 
<dt>1.</dt> 
<dd>Be <i>transparent, not opaque</i>. For example, in Charliecloud, containers are regular files and directories rather than a novel storage format. We aim to be compatible with standard UNIX tools and conventions. We assume the user is intelligent but unfamiliar with Charliecloud internals, and we are honest and straightforward with them about what is going on. We try to be explicit, rather than implicit or magical (too much “magic” leads to over-helping and confusion).</dd> 
<dt>2.</dt> 
<dd>Be <i>simple, not complex</i>. In Charliecloud, containers are just user processes. We use the minimum namespaces and implement only the right features; Charliecloud is far smaller in lines of code than competitors. We use technology familiar to HPC people and minimize dependencies. We embrace UNIX: “make each program do one thing well”. (UNIX traditions and concepts have staying power for a reason.) In particular, we don’t re-invent, re-build, and/or re-optimize what HPC has already done.</dd> 
<dt>3.</dt> 
<dd>Be <i>unprivileged</i>. Writing secure code is difficult and risky, so we don’t do it. Charliecloud does not maintain a security boundary. Instead, we trust the kernel and let it enforce security, just like HPC has done for years. Thus, Charliecloud stays fully unprivileged, with no root, no sudo, and no setuid or setcap helper programs.</dd>
</dl>
<h2>HOW DO I LEARN MORE?</h2> <ul> <li>Documentation: &lt;https://hpc.github.io/charliecloud&gt;</li> <li>GitLab repository: &lt;https://gitlab.com/charliecloud/charliecloud&gt;</li> <li>Mailing lists: &lt;https://lists.charliecloud.io&gt;</li> <li>We wrote an article for USENIX’s magazine <i>;login:</i> that explains in more detail the motivation for Charliecloud and the technology upon which it is based: &lt;https://www.usenix.org/publications/login/fall2017/priedhorsky&gt;</li> <li>For technical papers about Charliecloud, refer to the <i>Technical</i> <i>publications</i> section below.</li>
</ul><h2>WHO IS RESPONSIBLE?</h2>
<p>Contributors:</p> <ul> <li>Richard Berger &lt;&lt;rberger@lanl.gov&gt;&gt;</li> <li>Lucas Caudill &lt;&lt;lcaudill@lanl.gov&gt;&gt;</li> <li>Rusty Davis &lt;&lt;rustyd@lanl.gov&gt;&gt;</li> <li>Hunter Easterday &lt;&lt;heasterday@lanl.gov&gt;&gt;</li> <li>Oliver Freyermuth &lt;&lt;o.freyermuth@googlemail.com&gt;&gt;</li> <li>Shane Goff &lt;&lt;rgoff@lanl.gov&gt;&gt;</li> <li>Michael Jennings &lt;&lt;mej@lanl.gov&gt;&gt;</li> <li>Christoph Junghans &lt;&lt;junghans@lanl.gov&gt;&gt;</li> <li>Dave Love &lt;&lt;dave.love@manchester.ac.uk&gt;&gt;</li> <li>Jordan Ogas &lt;&lt;jogas@lanl.gov&gt;&gt;</li> <li>Kevin Pelzel &lt;&lt;kpelzel@lanl.gov&gt;&gt;</li> <li>Megan Phinney &lt;&lt;mphinney@lanl.gov&gt;&gt;</li> <li>Reid Priedhorsky &lt;&lt;reidpr@lanl.gov&gt;&gt;, co-founder and project lead</li> <li>Tim Randles &lt;&lt;trandles@lanl.gov&gt;&gt;, co-founder</li> <li>Benjamin “The Storm” Stormer &lt;&lt;bstormer@lanl.gov&gt;&gt;</li> <li>Meisam Tabriz &lt;&lt;meisam.tabriz@mpp.mpg.de&gt;&gt;</li> <li>Matthew Vernon &lt;&lt;mv3@sanger.ac.uk&gt;&gt;</li> <li>Peter Wienemann &lt;&lt;wienemann@physik.uni-bonn.de&gt;&gt;</li> <li>Lowell Wofford &lt;&lt;lowell@lanl.gov&gt;&gt;</li>
</ul><h2>HOW CAN I PARTICIPATE?</h2>
<p>Use our GitLab page: &lt;https://gitlab.com/charliecloud&gt;</p>
<p>Bug reports and feature requests should be filed as “Issues”. Questions, comments, support requests, and everything else should use our “Discussions”. Don’t worry if you put something in the wrong place; we’ll be more than happy to help regardless.</p>
<p>We also have mailing lists for users and developers: &lt;https://lists.charliecloud.io&gt;</p>
<p>Patches are much appreciated on the software itself as well as documentation. Optionally, please include in your first patch a credit for yourself in the list above.</p>
<p>We are friendly and welcoming of diversity on all dimensions.</p> <h2>TECHNICAL PUBLICATIONS</h2>
<p>If Charliecloud helped your research, or it was useful to you in any other context where bibliographic citations are appropriate, please cite the following open-access paper:</p> <p>Reid Priedhorsky and Tim Randles. “Charliecloud: Unprivileged containers for user-defined software stacks in HPC”, 2017. In <i>Proc. Supercomputing</i>. DOI: 10.1145/3126908.3126925 &lt;https://doi.org/10.1145/3126908.3126925&gt;.</p><p><i>Note:</i> This paper contains out-of-date number for the size of Charliecloud’s code. Please instead use the current number in the FAQ.</p>
<p>Other publications:</p> <dl> 
<dt>•</dt> 
<dd>We compared the performance of three HPC-specific container technologies against bare metal and found no concerns about performance degradation.</dd>
</dl> <p>Alfred Torrez, Tim Randles, and Reid Priedhorsky. “HPC container runtimes have minimal or no performance impact”, 2019. In <i>Proc. CANOPIE HPC</i> <i>Workshop @ SC</i>. DOI: 10.1109/CANOPIE-HPC49598.2019.00010 &lt;https://ieeexplore.ieee.org/document/8950978&gt;.</p><dl> 
<dt>•</dt> 
<dd>We demonstrated how low-privilege containers solve increasing demand for software flexibility in HPC centers.</dd>
</dl> <p>Reid Priedhorsky, R. Shane Canon, Timothy Randles, and Andrew J. Younge. “Minimizing privilege for building HPC containers”, 2021. In <i>Proc.</i> <i>Supercomputing</i>. DOI: 10.1145/3458817.3476187 &lt;https://doi.org/10.1145/3458817.3476187&gt;.</p><dl> 
<dt>•</dt> 
<dd>Charliecloud’s build cache performs competitively with the standard many-layered union filesystem approach and has structural advantages including a better diff format, lower cache overhead, and better file de-duplication.</dd>
</dl> <p>Reid Priedhorsky, Jordan Ogas, Claude H. (Rusty) Davis IV, Z. Noah Hounshel, Ashlyn Lee, Benjamin Stormer, and R. Shane Goff. “Charliecloud’s layer-free, Git-based container build cache”, 2023. In <i>Proc. CANOPIE HPC</i> <i>Workshop @ SC</i>. DOI: 10.1145/3624062.3624585 &lt;https://doi.org/10.1145/3624062.3624585&gt;.</p><dl> 
<dt>•</dt> 
<dd>We introduced a new root emulation approach that turns privileged operations requested by package managers into no-ops. Surprisingly, package managers don’t notice and the build works fine.</dd>
</dl> <p>Reid Priedhorsky, Michael Jennings, Megan Phinney. “Zero-consistency root emulation for unprivileged container image build”, 2024. In <i>Proc. CANOPIE</i> <i>HPC Workshop @ SC</i>. DOI: 10.1109/SCW63240.2024.00023 &lt;https://doi.org/10.1109/SCW63240.2024.00023&gt;.</p><h2>LICENSE AND INTELLECTUAL PROPERTY</h2>
<p>Charliecloud is open source software; you can redistribute it and/or modify it under the terms of the Apache License, Version 2.0. A copy is included in file LICENSE. You may not use this software except in compliance with the license.</p>
<p>Copyrights and patents are retained by contributors. No copyright assignment is required to contribute to Charliecloud. Please use the Git history to determine copyright for any specific contribution.</p>
<p>Notable copyright holders include:</p> <dl> 
<dt>•</dt> 
<dd>Triad National Security, LLC (contributions by LANL employees)</dd>
</dl><h3>Reporting bugs</h3>
<p>If Charliecloud was obtained from your Linux distribution, use your distribution’s bug reporting procedures.</p>
<p>Otherwise, report bugs to: &lt;https://github.com/hpc/charliecloud/issues&gt;</p> <h2>SEE ALSO</h2>
<p>ch-checkns(1), ch-completion.bash(7), ch-convert(1), ch-fromhost(1), ch-image(1), ch-run(1), ch-run-oci(1), ch-test(1),</p>
<p>Full documentation at: &lt;https://hpc.github.io/charliecloud&gt;</p> <h2>NOTE</h2>
<p>These man pages are for Charliecloud version 0.44 (Git commit 0.44).</p> <h2>Copyright</h2>
<p>contributors to the Charliecloud project, which has been established as “Charliecloud a Series of LF Projects, LLC”. For web site terms of use, trademark policy, and related information, please see: https://lfprojects.org.</p>
