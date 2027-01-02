---
title: "debsbom(1)"
name: "debsbom"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom/"
description: "debsbom – a SBOM tool for Debian"
---

<p>debsbom – a SBOM tool for Debian</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom [-h] [--version] [-v] [--progress | --json]
        [--print-completion {bash,zsh,tcsh}]
        {generate,merge,download,source-merge,repack,export,delta,trace-path,filter,sec-scan} ...</code></pre><h2>DESCRIPTION</h2>
<p>SBOM tool for Debian systems.</p>
<p><b>debsbom</b> generates SBOMs (Software Bill of Materials) for distributions based on Debian in the two standard formats SPDX &lt;https://www.spdx.org&gt; and CycloneDX &lt;https://www.cyclonedx.org&gt;.</p>
<p>The generated SBOM includes all installed binary packages and also contains Debian Source packages &lt;https://www.debian.org/doc/debian-policy/ch-source.html&gt;.</p>
<p>Source packages are especially relevant for security as CVEs in the Debian ecosystem are filed not against the installed binary packages, but source packages. The names of source and binary packages must not always be the same, and in some cases a single source package builds a number of binary packages.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>cmd</b></dt> 
<dd>sub command help <p>Possible choices: generate, merge, download, source-merge, repack, export, delta, trace-path, filter, sec-scan</p> </dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-v=0<b>,</b><b> --verbose=0</b></b></dt> 
<dd>be more verbose</dd> 
<dt><b>--progress=False</b></dt> 
<dd>report progress</dd> 
<dt><b>--json=False</b></dt> 
<dd>make output machine readable</dd> 
<dt><b>--print-completion</b></dt> 
<dd>print shell completion script <p>Possible choices: bash, zsh, tcsh</p> </dd>
</dl><h2>SUB-COMMANDS</h2> <dl> 
<dt><b>debsbom generate [-h] [-o OUT] [--distro-name DISTRO_NAME]</b></dt> 
<dd>[--distro-supplier DISTRO_SUPPLIER] <br/> [--distro-version DISTRO_VERSION] <br/> [--distro-summary DISTRO_SUMMARY] <br/> [--base-distro-vendor {debian,ubuntu}] <br/> [--cdx-standard {default,standard-bom}] <br/> [--spdx-namespace SPDX_NAMESPACE] <br/> [--cdx-serialnumber CDX_SERIALNUMBER] [--timestamp TIMESTAMP] <br/> [--add-meta-data key=value] [--validate] [-t {cdx,spdx}] <br/> [-r ROOT] [--from-pkglist] [--distro-arch DISTRO_ARCH] <br/> [--with-licenses] [--recommends-deps | --no-recommends-deps] <br/> [--suggests-deps | --no-suggests-deps]<b></b> <b>generate a SBOM for a Debian system</b></dd> 
<dt><b>debsbom merge [-h] [-o OUT] [--distro-name DISTRO_NAME]</b></dt> 
<dd>[--distro-supplier DISTRO_SUPPLIER] <br/> [--distro-version DISTRO_VERSION] <br/> [--distro-summary DISTRO_SUMMARY] <br/> [--base-distro-vendor {debian,ubuntu}] <br/> [--cdx-standard {default,standard-bom}] <br/> [--spdx-namespace SPDX_NAMESPACE] <br/> [--cdx-serialnumber CDX_SERIALNUMBER] [--timestamp TIMESTAMP] <br/> [--add-meta-data key=value] [--validate] [-t {cdx,spdx}] <br/> [--omit-roots] <br/> sboms [sboms ...]<b></b> <b>merge multiple SBOMs</b></dd> 
<dt><b>debsbom download [-h] [-t {cdx,spdx}] [--outdir OUTDIR] [--sources]</b></dt> 
<dd>[--binaries] [--skip-pkgs SKIP] <br/> [--resolver {debian-snapshot}] <br/> [bomin]<b></b> <b>download referenced packages</b></dd> 
<dt><b>debsbom source-merge [-h] [-t {cdx,spdx}]</b></dt> 
<dd>[--compress {no,bzip2,gzip,xz,zstd,lz4}] <br/> [--apply-patches] [--mtime MTIME] [--pkgdir PKGDIR] <br/> [--outdir OUTDIR] <br/> [bomin]<b></b> <b>merge referenced source packages</b></dd> 
<dt><b>debsbom repack [-h] [-t {cdx,spdx}] [--compress {no,bzip2,gzip,xz,zstd,lz4}]</b></dt> 
<dd>[--apply-patches] [--mtime MTIME] [--dldir DLDIR] <br/> [--outdir OUTDIR] <br/> [--format {standard-bom,standard-bom-package}] [--copy] <br/> [--validate] [--sources] [--binaries] <br/> bomin bomout<b></b> <b>repack sources and sbom</b></dd> 
<dt><b>debsbom export [-h] [-t {cdx,spdx}] [--format {graphml}] [bomin] [out]</b></dt> 
<dd>export SBOM as graph</dd> 
<dt><b>debsbom delta [-h] [-o OUT] [--distro-name DISTRO_NAME]</b></dt> 
<dd>[--distro-supplier DISTRO_SUPPLIER] <br/> [--distro-version DISTRO_VERSION] <br/> [--distro-summary DISTRO_SUMMARY] <br/> [--base-distro-vendor {debian,ubuntu}] <br/> [--cdx-standard {default,standard-bom}] <br/> [--spdx-namespace SPDX_NAMESPACE] <br/> [--cdx-serialnumber CDX_SERIALNUMBER] [--timestamp TIMESTAMP] <br/> [--add-meta-data key=value] [--validate] [-t {cdx,spdx}] <br/> base_sbom target_sbom<b></b> <b>list components changed in target SBOM</b></dd> 
<dt><b>debsbom trace-path [-h] [-t {cdx,spdx}] [--format {text,json,ref,dot}]</b></dt> 
<dd>[--mode {shortest,all-shortest,all}] <br/> [bomin] source<b></b> <b>trace path between components</b></dd> 
<dt><b>debsbom filter [-h] [-t {cdx,spdx}] [--sources] [--binaries] [--validate]</b></dt> 
<dd>[-p PACKAGE] <br/> bomin bomout<b></b> <b>filter SBOM</b></dd> 
<dt><b>debsbom sec-scan [-h] [-t {cdx,spdx}] [--author AUTHOR]</b></dt> 
<dd>[--default-product {component,distribution}] <br/> [--product PRODUCT] [--db DB] [--distro DISTRO] [--update-db] <br/> [--filter FILTER] [-f {text,json,sarif,vex}] <br/> [--min-urgency {high,medium,low,unimportant,end-of-life,not-yet-assigned}] <br/> [--tracker TRACKER] [--with-paths-to-root] <br/> [bomin]<b></b> <b>check SBOM for security vulnerabilities</b></dd>
</dl><h2>EXAMPLES</h2>
<p>The following examples are based on common use-cases.</p> <h3>Generate</h3>
<p>Generation happens fully offline and can run against an arbitrary root directory.</p> <h3>Local System</h3>
<p>Generate a CycloneDX SBOM of the current system.</p> 
<pre>debsbom --progress generate -t cdx -o sbom
# output in sbom.cdx.json
</pre>
<h3>Container Rootfs</h3>
<p>Create the SBOM of a Debian-based container (rootless). The <b>debsbom</b> tool hereby is used from the host (e.g. from a Python venv).</p>
<p>Using Podman &lt;https://podman.io/&gt;:</p> 
<pre>CRT=$(podman create debian:bookworm)
CHROOT=$(podman unshare podman mount $CRT)
podman unshare debsbom generate -t spdx --root $CHROOT
</pre>
<p>In CI-like environments, it is often more practical to use skopeo &lt;https://github.com/podman-container-tools/skopeo&gt; and umoci &lt;https://github.com/opencontainers/umoci&gt; instead:</p> 
<pre>skopeo copy docker://debian:bookworm oci:debian:bookworm
umoci raw unpack --rootless --image debian:bookworm ./rootfs
debsbom generate -t spdx --root ./rootfs
</pre>
<h3>From Package List</h3>
<p>Create the SBOM from a package list. The so provided packages will still be enriched with any available data from the apt cache.</p> 
<pre>echo &quot;htop 3.4.1-5 amd64&quot; | debsbom generate --from-pkglist
# or in isar manifest format
echo &quot;json-c|0.16-2|libjson-c5:amd64|0.16-2&quot; | debsbom generate --from-pkglist
# or with PURLs
echo &quot;pkg:deb/debian/htop@3.4.1-5?arch=amd64&quot; | debsbom generate --from-pkglist
</pre>
<p>It further is possible to inject a dpkg status file via stdin (e.g. if you only have that file). The data is then also resolved from the apt-cache (if available), but this usually only makes sense if you don't have a chroot and want to create the sbom just from the data in the file.</p> 
<pre>cat path/to/dpkg/status | debsbom generate --from-pkglist
</pre>
<p>Please mind that only packages that are passed via the package list are included in the resulting SBOM. This leaves out any dependencies that you might expect to see for a package. If you want to have these included you also need to explicitly pass them in the package list.</p> <h3>Download</h3>
<p>Lookup all packages on the <b>snapshot.debian.org</b> mirror and download all binary and source artifacts referenced in an SBOM:</p> 
<pre>debsbom --progress \
    download --outdir downloads --sources --binaries sbom.cdx.json
find downloads -mindepth 1 -maxdepth 1
# downloads/.cache   &lt;- debsbom metadata to map packages to artifacts
# downloads/sources  &lt;- files related to source packages (e.g. .dsc, .orig.tar)
# downloads/binaries &lt;- .deb files
</pre>
<p>It is also possible to download multiple packages by name, version and architecture:</p> 
<pre>cat &lt;&lt;EOF | debsbom download --binaries --sources
cpp 4:12.2.0-3 amd64
guestfs-tools 1.52.3-1 source
EOF
</pre>
<p>Alternatively, the download can be executed from the container image:</p> 
<pre>echo &quot;guestfs-tools 1.52.3-1 source&quot; | \
docker run -v$(pwd)/downloads:/mnt/downloads -i ghcr.io/siemens/debsbom:latest \
    debsbom download --outdir /mnt/downloads --sources
</pre>
<h3>Merge Source Packages</h3>
<p>Debian source packages consist of a <b>.dsc</b> file along with one or more related artifacts. The source-merge command takes care of merging all referenced artifacts of a debian source package into a single archive. All referenced files have to be downloaded upfront, by using the download command.</p>
<p><b>Note:</b></p> <p>Internally, the <b>dpkg-source</b> command from the <b>dpkg-dev</b> package is used to perform the merge.</p><p>The following example merges all debian source packages referenced in the <b>sbom.cdx.json</b>, applies the debian patches and compresses the new artifacts with ZStandard.</p> 
<pre>debsbom --progress \
    source-merge \
        --compress zstd \
        --apply-patches \
        sbom.cdx.json
</pre>
<h3>Repack Artifacts</h3>
<p>The repack command is similar to the source-merge command but performs additional steps to re-layout the downloaded artifacts and recreate the SBOM. The following example generates a <b>standard-bom-package</b> source distribution archive.</p> 
<pre>debsbom --progress repack \
    --dldir downloads \
    --outdir source-archive \
    --compress zstd \
    --apply-patches \
    --validate \
    sbom.cdx.json sbom.packed.cdx.json
</pre>
<p>It further is possible to only repack (and update in the SBOM) a subset of packages. For that, provide both an SBOM, as well as a set of &quot;to-be-processed&quot; packages via stdin.</p> 
<pre>echo &quot;bash 5.2.37-2 source&quot; | debsbom -v repack sbom-in.json sbom-out.json
</pre>
<h3>Compare SBOMs</h3>
<p>The SBOMs produced by <b>debsbom</b> can be further processed with existing tools – for example, the CycloneDX CLI &lt;https://github.com/CycloneDX/cyclonedx-cli&gt;. Comparing two SBOMs directly is outside the scope of <b>debsbom</b>, but you can determine which components have changed by using a short snippet such as the one shown below.</p> <h3>Locate Changes</h3> 
<pre>cyclonedx-cli diff --component-versions --output-format json \
    sbom.old.cdx.json sbom.cdx.json | \
jq -r '.componentVersions[] | select(.added!=[] or .removed!=[]) | {&quot;added&quot;: .added[0].purl, &quot;removed&quot;: .removed[0].purl}'
# {&quot;added&quot;, &quot;purl-a-1.1&quot;, &quot;removed&quot;: &quot;purl-a-1.0&quot;}
# {...}
</pre>
<p>A similar output can be generated by just using <b>jq</b> and <b>diff</b>:</p> 
<pre>diff --color \
    &lt;(jq -r --sort-keys '.components[].purl' sbom.old.cdx.json) \
    &lt;(jq -r --sort-keys '.components[].purl' sbom.cdx.json)
</pre>
<h3>Identify new Components</h3>
<p>Consider you only want to know the changed and added components, e.g. for license clearing.</p> 
<pre>PURLS=$( \
    diff -U0 \
        &lt;(jq -r --sort-keys '.components[].purl' sbom.old.cdx.json) \
        &lt;(jq -r --sort-keys '.components[].purl' sbom.cdx.json) \
        | grep ^+pkg | sed 's/^+//' \
)
</pre>
<p>The PURLs can be used as input to debsbom to download / merge components:</p> 
<pre>echo &quot;$PURLS&quot; | debsbom download --sources --binaries
</pre>
<p>Once downloaded, it is possible to merge the source packages:</p> 
<pre>echo &quot;$PURLS&quot; | debsbom source-merge --apply-patches
</pre>
<p>And the same list of packages can be repacked:</p> 
<pre>echo &quot;$PURLS&quot; | debsbom repack \
    --apply-patches
    sbom.cdx.json \
    sbom.cdx.repacked.json
</pre>
<h3>Delta SBOMs</h3>
<p>The delta command compares a base (reference) SBOM with a target (new) SBOM and produces a new SBOM containing only the components present in the target. The typical use-case is identifying newly added or changed components between two builds or releases.</p>
<p>Use <b>debsbom delta</b> when you only want to see changed or added components, e.g., to generate an SBOM for license clearance.</p> 
<pre>debsbom delta sbom.old.cdx.json sbom.cdx.json extras.cdx.json
</pre>
<p>You can also pass SBOMs via stdin, but you also have to pass the SBOM type in this case:</p> 
<pre>cat sbom.old.spdx.json sbom.spdx.json | debsbom delta -t spdx - - -o -
</pre>
<h3>Export as Graph</h3>
<p>The export command allows one to convert the SBOM into various graph representations. These can be used as input to graph visualization and analysis tooling (like Gephi).</p>
<p><b>Note:</b></p> <p>We recommend to use the SPDX format as input, as this describes inter package relations more precisely.</p><p>Convert the SPDX SBOM to GraphML:</p> 
<pre>debsbom export sbom.spdx.json sbom-graph.graphml
</pre>
<h3>Merging multiple SBOMs</h3>
<p>The merge command merges multiple SBOMs hierarchically. The intended use-case is to combine multiple SBOMs describing a Debian-based distribution. A good example is the rootfs and the initrd of a Linux distribution.</p>
<p>Merge two SBOMs representing the above case:</p> 
<pre>debsbom merge rootfs.spdx.json initrd.spdx.json -o merged.spdx.json
</pre>
<p>You can also pass SBOMs via stdin, but you also have to pass the SBOM type in this case:</p> 
<pre>cat rootfs.spdx.json initrd.spdx.json | debsbom merge -t spdx -o merged.spdx.json -
</pre>
<h3>Filter packages of an SBOM</h3>
<p>The filter command filters selected packages in an SBOM.</p>
<p>You can filter to include only binary or source packages:</p> 
<pre>debsbom filter --binaries sbom.spdx.json filtered.spdx.json
debsbom filter --sources sbom.spdx.json filtered.spdx.json
</pre>
<p>You can also get the subgraph for a specific package:</p> 
<pre>debsbom filter --package debsbom sbom.spdx.json package-filtered.spdx.json
</pre>
<p>Combining multiple filters are logically <b>and``ed. The following would give you all source packages ``debsbom</b> transitively depends on:</p> 
<pre>debsbom filter --sources --package debsbom sbom.spdx.json package-source-filtered.spdx.json
</pre>
<h3>License-Clearing Workflow</h3>
<p><b>debsbom</b> can be used for license clearing. The license clearing workflow could look like this:</p>
<p>First, generate a CycloneDX SBOM of a rootfs:</p> 
<pre>debsbom --progress generate -r path/to/the/rootfs -t cdx -o sbom
# output in sbom.cdx.json
</pre>
<p>Use the generated SBOM to download all source packages:</p> 
<pre>debsbom --progress download --outdir downloads --sources sbom.cdx.json
# the downloaded files will be in downloads/sources/&lt;archive&gt;
</pre>
<p>You will notice that there is no single file for each source package. Instead there is multiple: the .dsc file, an .orig.tar tarball, maybe some patches and more. <b>debsbom</b> provides an easy way to combine them into a single tarball that can be used in most license clearing platforms:</p> 
<pre>debsbom --progress source-merge --compress zstd --apply-patches sbom.cdx.json
# merged and patched compressed tarballs are in downloads/sources/&lt;archive&gt;
</pre>
<p>Now there is a single compressed file for each source package.</p>
<p><b>Note:</b></p> <p>If you only need to work on a smaller subset of packages you can pass a package list via stdin. See the above sections for concrete examples how to do that.</p><p>Alternatively you can use the repack command to rewrite the SBOM and repack the downloaded artifacts in a format-specific way:</p> 
<pre>debsbom --progress repack \
    --format standard-bom-package \
    --dldir downloads \
    --compress zstd \
    --apply-patches \
    --validate \
    sbom.cdx.json sbom.packed.cdx.json
</pre>
<p>This step is very specific to the actual use-case you have. Right now the only available format is <b>standard-bom-package</b>, which created a directory structure and rewrites the SBOM to reference all source packages directly in there. If you want to see more formats you can open an issue, or even better, contribute it directly.</p> <h3>Vulnerability Analysis</h3>
<p><b>debsbom</b> can check a Debian SBOM for known vulnerabilities based on of the Debian Security Tracker &lt;https://security-tracker.debian.org/tracker/&gt;. Reports can be generated in various formats, including OpenVEX and SARIF.</p>
<p>The following example demonstrates how to generate an OpenVEX report for all components in the SBOM. The result can be used as input to other vulnerability analysis tooling that is not capable of correctly handling components with patch versions.</p> 
<pre>debsbom sec-scan \
    --update-db \
    --author &quot;Test &lt;test@example.com&gt;&quot; \
    --format vex \
    sbom.cdx.json \
&gt; result.vex
</pre>
<p>When scanning SBOMs of existing products, it is often necessary to evaluate the impact of a vulnerability in the context of the overall system. For example, a vulnerability in a component may not be exploitable because the vulnerable code path is not in use. To identify who can make this assessment, you can emit the path from the vulnerable component to the root component (similar to <b>debsbom trace-path</b>) on a per-vulnerability basis:</p> 
<pre>debsbom sec-scan \
    --format json \
    --with-paths-to-root \
    sbom.cdx.json \
| jq | less
</pre>
<h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b>, <b>debsbom-decisions(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
