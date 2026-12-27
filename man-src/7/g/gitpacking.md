---
title: "gitpacking(7)"
name: "gitpacking"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gitpacking/"
description: "gitpacking – Advanced concepts related to packing in Git"
---

<p>gitpacking – Advanced concepts related to packing in Git</p> <h2>SYNOPSIS</h2>
<pre><code>gitpacking</code></pre><h2>DESCRIPTION</h2>
<p>This document aims to describe some advanced concepts related to packing in Git.</p>
<p>Many concepts are currently described scattered between manual pages of various Git commands, including <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1), <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1), and others, as well as <b>gitformat-pack</b>(5), and parts of the <b>Documentation/technical</b> tree.</p>
<p>There are many aspects of packing in Git that are not covered in this document that instead live in the aforementioned areas. Over time, those scattered bits may coalesce into this document.</p> <h2>PSEUDO-MERGE BITMAPS</h2>
<p><br/>
<b>Note</b></p><p>Pseudo-merge bitmaps are considered an experimental feature, so the configuration and many of the ideas are subject to change.</p>
 <h3>Background</h3>
<p>Reachability bitmaps are most efficient when we have on-disk stored bitmaps for one or more of the starting points of a traversal. For this reason, Git prefers storing bitmaps for commits at the tips of refs, because traversals tend to start with those points.</p>
<p>But if you have a large number of refs, it’s not feasible to store a bitmap for <i>every</i> ref tip. It takes up space, and just OR-ing all of those bitmaps together is expensive.</p>
<p>One way we can deal with that is to create bitmaps that represent <i>groups</i> of refs. When a traversal asks about the entire group, then we can use this single bitmap instead of considering each ref individually. Because these bitmaps represent the set of objects which would be reachable in a hypothetical merge of all of the commits, we call them pseudo-merge bitmaps.</p> <h3>Overview</h3>
<p>A &quot;pseudo-merge bitmap&quot; is used to refer to a pair of bitmaps, as follows:</p>
<p>Commit bitmap</p>
<p>A bitmap whose set bits describe the set of commits included in the pseudo-merge’s &quot;merge&quot; bitmap (as below).</p>
<p>Merge bitmap</p>
<p>A bitmap whose set bits describe the reachability closure over the set of commits in the pseudo-merge’s &quot;commits&quot; bitmap (as above). An identical bitmap would be generated for an octopus merge with the same set of parents as described in the commits bitmap.</p>
<p>Pseudo-merge bitmaps can accelerate bitmap traversals when all commits for a given pseudo-merge are listed on either side of the traversal, either directly (by explicitly asking for them as part of the <b>HAVES</b> or <b>WANTS</b>) or indirectly (by encountering them during a fill-in traversal).</p> <h3>Use-cases</h3>
<p>For example, suppose there exists a pseudo-merge bitmap with a large number of commits, all of which are listed in the <b>WANTS</b> section of some bitmap traversal query. When pseudo-merge bitmaps are enabled, the bitmap machinery can quickly determine there is a pseudo-merge which satisfies some subset of the wanted objects on either side of the query. Then, we can inflate the EWAH-compressed bitmap, and <b>OR</b> it in to the resulting bitmap. By contrast, without pseudo-merge bitmaps, we would have to repeat the decompression and <b>OR</b>-ing step over a potentially large number of individual bitmaps, which can take proportionally more time.</p>
<p>Another benefit of pseudo-merges arises when there is some combination of (a) a large number of references, with (b) poor bitmap coverage, and (c) deep, nested trees, making fill-in traversal relatively expensive. For example, suppose that there are a large enough number of tags where bitmapping each of the tags individually is infeasible. Without pseudo-merge bitmaps, computing the result of, say, <b>git</b> <b>rev-list</b> <b>--use-bitmap-index</b> <b>--count</b> <b>--objects</b> <b>--tags</b> would likely require a large amount of fill-in traversal. But when a large quantity of those tags are stored together in a pseudo-merge bitmap, the bitmap machinery can take advantage of the fact that we only care about the union of objects reachable from all of those tags, and answer the query much faster.</p> <h3>Configuration</h3>
<p>Reference tips are grouped into different pseudo-merge groups according to two criteria. A reference name matches one or more of the defined pseudo-merge patterns, and optionally one or more capture groups within that pattern which further partition the group.</p>
<p>Within a group, commits may be considered &quot;stable&quot;, or &quot;unstable&quot; depending on their age. These are adjusted by setting the <b>bitmapPseudoMerge.</b><i>&lt;name&gt;</i><b>.stableThreshold</b> and <b>bitmapPseudoMerge.</b><i>&lt;name&gt;</i><b>.threshold</b> configuration values, respectively.</p>
<p>All stable commits are grouped into pseudo-merges of equal size (<b>bitmapPseudoMerge.</b><i>&lt;name&gt;</i><b>.stableSize</b>). If the <b>stableSize</b> configuration is set to, say, 100, then the first 100 commits (ordered by committer date) which are older than the <b>stableThreshold</b> value will form one group, the next 100 commits will form another group, and so on.</p>
<p>Among unstable commits, the pseudo-merge machinery will attempt to combine older commits into large groups as opposed to newer commits which will appear in smaller groups. This is based on the heuristic that references whose tip commit is older are less likely to be modified to point at a different commit than a reference whose tip commit is newer.</p>
<p>The size of groups is determined by a power-law decay function, and the decay parameter roughly corresponds to &quot;k&quot; in <b>f</b>(<b>n</b>) <b>=</b> <b>C*n^</b>(<b>-k/100</b>), where <b>f</b>(<b>n</b>) describes the size of the <b>n</b>-th pseudo-merge group. The sample rate controls what percentage of eligible commits are considered as candidates. The threshold parameter indicates the minimum age (so as to avoid including too-recent commits in a pseudo-merge group, making it less likely to be valid). The &quot;maxMerges&quot; parameter sets an upper-bound on the number of pseudo-merge commits an individual group</p>
<p>The &quot;stable&quot;-related parameters control &quot;stable&quot; pseudo-merge groups, comprised of a fixed number of commits which are older than the configured &quot;stable threshold&quot; value and may be grouped together in chunks of &quot;stableSize&quot; in order of age.</p>
<p>The exact configuration for pseudo-merges is as follows:</p>

<p><br/>
<b>Note</b></p><p>The configuration options in <b>bitmapPseudoMerge.*</b> are considered EXPERIMENTAL and may be subject to change or be removed entirely in the future. For more information about the pseudo-merge bitmap feature, see the &quot;Pseudo-merge bitmaps&quot; section of <b>gitpacking</b>(7).</p>
 <p>bitmapPseudoMerge.&lt;name&gt;.pattern</p>
<p>Regular expression used to match reference names. Commits pointed to by references matching this pattern (and meeting the below criteria, like <b>bitmapPseudoMerge.</b><i>&lt;name&gt;</i><b>.sampleRate</b> and <b>bitmapPseudoMerge.</b><i>&lt;name&gt;</i><b>.threshold</b>) will be considered for inclusion in a pseudo-merge bitmap.</p><p>Commits are grouped into pseudo-merge groups based on whether or not any reference(s) that point at a given commit match the pattern, which is an extended regular expression.</p>
<p>Within a pseudo-merge group, commits may be further grouped into sub-groups based on the capture groups in the pattern. These sub-groupings are formed from the regular expressions by concatenating any capture groups from the regular expression, with a <i>-</i> dash in between.</p>
<p>For example, if the pattern is <b>refs/tags/</b>, then all tags (provided they meet the below criteria) will be considered candidates for the same pseudo-merge group. However, if the pattern is instead <b>refs/remotes/</b>([<b>0-9</b>])<b>+/tags/</b>, then tags from different remotes will be grouped into separate pseudo-merge groups, based on the remote number.</p> <p>bitmapPseudoMerge.&lt;name&gt;.decay</p>
<p>Determines the rate at which consecutive pseudo-merge bitmap groups decrease in size. Must be non-negative. This parameter can be thought of as <b>k</b> in the function <b>f</b>(<b>n</b>) <b>=</b> <b>C</b> <b>*</b> <b>n^-k</b>, where <b>f</b>(<b>n</b>) is the size of the `n`th group.</p><p>Setting the decay rate equal to <b>0</b> will cause all groups to be the same size. Setting the decay rate equal to <b>1</b> will cause the <b>n</b>`th <b>group</b> <b>to</b> <b>be</b> `1/n the size of the initial group. Higher values of the decay rate cause consecutive groups to shrink at an increasing rate. The default is <b>1</b>.</p>
<p>If all groups are the same size, it is possible that groups containing newer commits will be able to be used less often than earlier groups, since it is more likely that the references pointing at newer commits will be updated more often than a reference pointing at an old commit.</p> <p>bitmapPseudoMerge.&lt;name&gt;.sampleRate</p>
<p>Determines the proportion of non-bitmapped commits (among reference tips) which are selected for inclusion in an unstable pseudo-merge bitmap. Must be greater than <b>0</b> and less than or equal to <b>1</b>. The default is <b>1</b>.</p>
<p>bitmapPseudoMerge.&lt;name&gt;.threshold</p>
<p>Determines the minimum age of non-bitmapped commits (among reference tips, as above) which are candidates for inclusion in an unstable pseudo-merge bitmap. The default is <b>1.week.ago</b>.</p>
<p>bitmapPseudoMerge.&lt;name&gt;.maxMerges</p>
<p>Determines the maximum number of pseudo-merge commits among which commits may be distributed.</p><p>For pseudo-merge groups whose pattern does not contain any capture groups, this setting is applied for all commits matching the regular expression. For patterns that have one or more capture groups, this setting is applied for each distinct capture group.</p>
<p>For example, if your capture group is <b>refs/tags/</b>, then this setting will distribute all tags into a maximum of <b>maxMerges</b> pseudo-merge commits. However, if your capture group is, say, <b>refs/remotes/</b>([<b>0-9</b>]<b>+</b>)<b>/tags/</b>, then this setting will be applied to each remote’s set of tags individually.</p>
<p>Must be non-negative. The default value is 64.</p> <p>bitmapPseudoMerge.&lt;name&gt;.stableThreshold</p>
<p>Determines the minimum age of commits (among reference tips, as above, however stable commits are still considered candidates even when they have been covered by a bitmap) which are candidates for a stable a pseudo-merge bitmap. The default is <b>1.month.ago</b>.</p><p>Setting this threshold to a smaller value (e.g., 1.week.ago) will cause more stable groups to be generated (which impose a one-time generation cost) but those groups will likely become stale over time. Using a larger value incurs the opposite penalty (fewer stable groups which are more useful).</p> <p>bitmapPseudoMerge.&lt;name&gt;.stableSize</p>
<p>Determines the size (in number of commits) of a stable psuedo-merge bitmap. The default is <b>512</b>.</p> <h3>Examples</h3>
<p>Suppose that you have a repository with a large number of references, and you want a bare-bones configuration of pseudo-merge bitmaps that will enhance bitmap coverage of the <b>refs/</b> namespace. You may start with a configuration like so:</p>
 <pre>[bitmapPseudoMerge &quot;all&quot;]
        pattern = &quot;refs/&quot;
        threshold = now
        stableThreshold = never
        sampleRate = 1
        maxMerges = 64</pre> 
<p>This will create pseudo-merge bitmaps for all references, regardless of their age, and group them into 64 pseudo-merge commits.</p>
<p>If you wanted to separate tags from branches when generating pseudo-merge commits, you would instead define the pattern with a capture group, like so:</p>
 <pre>[bitmapPseudoMerge &quot;all&quot;]
        pattern = &quot;refs/(heads/tags)/&quot;</pre> 
<p>Suppose instead that you are working in a fork-network repository, with each fork specified by some numeric ID, and whose refs reside in <b>refs/virtual/NNN/</b> (where <b>NNN</b> is the numeric ID corresponding to some fork) in the network. In this instance, you may instead write something like:</p>
 <pre>[bitmapPseudoMerge &quot;all&quot;]
        pattern = &quot;refs/virtual/([0-9]+)/(heads|tags)/&quot;
        threshold = now
        stableThreshold = never
        sampleRate = 1
        maxMerges = 64</pre> 
<p>Which would generate pseudo-merge group identifiers like &quot;1234-heads&quot;, and &quot;5678-tags&quot; (for branches in fork &quot;1234&quot;, and tags in remote &quot;5678&quot;, respectively).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
