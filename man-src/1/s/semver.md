---

title: "semver(1)"
name: "semver"
section: "1"
letter: "s"
url: "/docs/linux/man/1-semver/"
description: "semver – The semantic versioner for npm"
---

<p><b>semver</b> - The semantic versioner for npm</p> <h2>Install</h2> <pre>npm install semver</pre> <h2>Usage</h2>
<p>As a node module:</p> <pre>const semver = require('semver')
semver.valid('1.2.3') // '1.2.3'
semver.valid('a.b.c') // null
semver.clean('  =v1.2.3   ') // '1.2.3'
semver.satisfies('1.2.3', '1.x || &gt;=2.5.0 || 5.0.0 - 7.2.3') // true
semver.gt('1.2.3', '9.8.7') // false
semver.lt('1.2.3', '9.8.7') // true
semver.minVersion('&gt;=1.0.0') // '1.0.0'
semver.valid(semver.coerce('v2')) // '2.0.0'
semver.valid(semver.coerce('42.6.7.9.3-alpha')) // '42.6.7'</pre> <p>You can also just load the module for the function that you care about if <br/> you'd like to minimize your footprint.</p> <pre>// load the whole API at once in a single object
const semver = require('semver')
// or just load the bits you need
// all of them listed here, just pick and choose what you want
// classes
const SemVer = require('semver/classes/semver')
const Comparator = require('semver/classes/comparator')
const Range = require('semver/classes/range')
// functions for working with versions
const semverParse = require('semver/functions/parse')
const semverValid = require('semver/functions/valid')
const semverClean = require('semver/functions/clean')
const semverInc = require('semver/functions/inc')
const semverDiff = require('semver/functions/diff')
const semverMajor = require('semver/functions/major')
const semverMinor = require('semver/functions/minor')
const semverPatch = require('semver/functions/patch')
const semverPrerelease = require('semver/functions/prerelease')
const semverCompare = require('semver/functions/compare')
const semverRcompare = require('semver/functions/rcompare')
const semverCompareLoose = require('semver/functions/compare-loose')
const semverCompareBuild = require('semver/functions/compare-build')
const semverSort = require('semver/functions/sort')
const semverRsort = require('semver/functions/rsort')
// low-level comparators between versions
const semverGt = require('semver/functions/gt')
const semverLt = require('semver/functions/lt')
const semverEq = require('semver/functions/eq')
const semverNeq = require('semver/functions/neq')
const semverGte = require('semver/functions/gte')
const semverLte = require('semver/functions/lte')
const semverCmp = require('semver/functions/cmp')
const semverCoerce = require('semver/functions/coerce')
// working with ranges
const semverSatisfies = require('semver/functions/satisfies')
const semverMaxSatisfying = require('semver/ranges/max-satisfying')
const semverMinSatisfying = require('semver/ranges/min-satisfying')
const semverToComparators = require('semver/ranges/to-comparators')
const semverMinVersion = require('semver/ranges/min-version')
const semverValidRange = require('semver/ranges/valid')
const semverOutside = require('semver/ranges/outside')
const semverGtr = require('semver/ranges/gtr')
const semverLtr = require('semver/ranges/ltr')
const semverIntersects = require('semver/ranges/intersects')
const semverSimplifyRange = require('semver/ranges/simplify')
const semverRangeSubset = require('semver/ranges/subset')</pre> <p>As a command-line utility:</p> <pre>$ semver -h
A JavaScript implementation of the https://semver.org/ specification
Copyright Isaac Z. Schlueter
Usage: semver [options] &lt;version&gt; [&lt;version&gt; [...]]
Prints valid versions sorted by SemVer precedence
Options:
-r --range &lt;range&gt;
        Print versions that match the specified range.
-i --increment [&lt;level&gt;]
        Increment a version by the specified level.  Level can
        be one of: major, minor, patch, premajor, preminor,
        prepatch, prerelease, or release.  Default level is 'patch'.
        Only one version may be specified.
--preid &lt;identifier&gt;
        Identifier to be used to prefix premajor, preminor,
        prepatch or prerelease version increments.
-l --loose
        Interpret versions and ranges loosely
-n &lt;0|1|false&gt;
        Base number for prerelease identifier (default: 0).
        Use false to omit the number altogether.
-p --include-prerelease
        Always include prerelease versions in range matching
-c --coerce
        Coerce a string into SemVer if possible
        (does not imply --loose)
--rtl
        Coerce version strings right to left
--ltr
        Coerce version strings left to right (default)
Program exits successfully if any valid version satisfies
all supplied ranges, and prints all satisfying versions.
If no satisfying versions are found, then exits failure.
Versions are printed in ascending order, so supplying
multiple versions to the utility will just sort them.</pre> <h2>Versions</h2>
<p>A &quot;version&quot; is described by the <b>v2.0.0</b> specification found at <br/> https://semver.org/</p>
<p>A leading <b>&quot;=&quot;</b> or <b>&quot;v&quot;</b> character is stripped off and ignored. <br/> Support for stripping a leading &quot;v&quot; is kept for compatibility with <b>v1.0.0</b> of the SemVer <br/> specification but should not be used anymore.</p> <h2>Ranges</h2>
<p>A <b>version range</b> is a set of <b>comparators</b> that specify versions <br/> that satisfy the range.</p>
<p>A <b>comparator</b> is composed of an <b>operator</b> and a <b>version</b>. The set <br/> of primitive <b>operators</b> is:</p>
 <ul> <li><b>&lt;</b> Less than</li> <li><b>&lt;=</b> Less than or equal to</li> <li><b>&gt;</b> Greater than</li> <li><b>&gt;=</b> Greater than or equal to</li> <li><b>=</b> Equal. If no operator is specified, then equality is assumed, <br/> so this operator is optional but MAY be included.  </li>
</ul> <p>For example, the comparator <b>&gt;=1.2.7</b> would match the versions <br/> <b>1.2.7</b>, <b>1.2.8</b>, <b>2.5.3</b>, and <b>1.3.9</b>, but not the versions <b>1.2.6</b> <br/> or <b>1.1.0</b>. The comparator <b>&gt;1</b> is equivalent to <b>&gt;=2.0.0</b> and <br/> would match the versions <b>2.0.0</b> and <b>3.1.0</b>, but not the versions <br/> <b>1.0.1</b> or <b>1.1.0</b>.</p>
<p>Comparators can be joined by whitespace to form a <b>comparator set</b>, <br/> which is satisfied by the <b>intersection</b> of all of the comparators <br/> it includes.</p>
<p>A range is composed of one or more comparator sets, joined by <b>||</b>. A <br/> version matches a range if and only if every comparator in at least <br/> one of the <b>||</b>-separated comparator sets is satisfied by the version.</p>
<p>For example, the range <b>&gt;=1.2.7 &lt;1.3.0</b> would match the versions <br/> <b>1.2.7</b>, <b>1.2.8</b>, and <b>1.2.99</b>, but not the versions <b>1.2.6</b>, <b>1.3.0</b>, <br/> or <b>1.1.0</b>.</p>
<p>The range <b>1.2.7 || &gt;=1.2.9 &lt;2.0.0</b> would match the versions <b>1.2.7</b>, <br/> <b>1.2.9</b>, and <b>1.4.6</b>, but not the versions <b>1.2.8</b> or <b>2.0.0</b>.</p> <h3>Prerelease Tags</h3>
<p>If a version has a prerelease tag (for example, <b>1.2.3-alpha.3</b>) then <br/> it will only be allowed to satisfy comparator sets if at least one <br/> comparator with the same <b>[major, minor, patch]</b> tuple also has a <br/> prerelease tag.</p>
<p>For example, the range <b>&gt;1.2.3-alpha.3</b> would be allowed to match the <br/> version <b>1.2.3-alpha.7</b>, but it would <i>not</i> be satisfied by <br/> <b>3.4.5-alpha.9</b>, even though <b>3.4.5-alpha.9</b> is technically &quot;greater <br/> than&quot; <b>1.2.3-alpha.3</b> according to the SemVer sort rules. The version <br/> range only accepts prerelease tags on the <b>1.2.3</b> version. <br/> Version <b>3.4.5</b> <i>would</i> satisfy the range because it does not have a <br/> prerelease flag, and <b>3.4.5</b> is greater than <b>1.2.3-alpha.7</b>.</p>
<p>The purpose of this behavior is twofold. First, prerelease versions <br/> frequently are updated very quickly, and contain many breaking changes <br/> that are (by the author's design) not yet fit for public consumption. <br/> Therefore, by default, they are excluded from range-matching <br/> semantics.</p>
<p>Second, a user who has opted into using a prerelease version has <br/> indicated the intent to use <i>that specific</i> set of <br/> alpha/beta/rc versions. By including a prerelease tag in the range, <br/> the user is indicating that they are aware of the risk. However, it <br/> is still not appropriate to assume that they have opted into taking a <br/> similar risk on the <i>next</i> set of prerelease versions.</p>
<p>Note that this behavior can be suppressed (treating all prerelease <br/> versions as if they were normal versions, for range-matching) <br/> by setting the <b>includePrerelease</b> flag on the options <br/> object to any <br/> <a href="https://github.com/npm/node-semver#functions"><i>functions</i></a> that do <br/> range matching.</p> <h3>Prerelease Identifiers</h3>
<p>The method <b>.inc</b> takes an additional <b>identifier</b> string argument that <br/> will append the value of the string as a prerelease identifier:</p> <pre>semver.inc('1.2.3', 'prerelease', 'beta')
// '1.2.4-beta.0'</pre> <p>command-line example:</p> <pre>$ semver 1.2.3 -i prerelease --preid beta
1.2.4-beta.0</pre> <p>Which then can be used to increment further:</p> <pre>$ semver 1.2.4-beta.0 -i prerelease
1.2.4-beta.1</pre> <p>To get out of the prerelease phase, use the <b>release</b> option:</p> <pre>$ semver 1.2.4-beta.1 -i release
1.2.4</pre> <h3>Prerelease Identifier Base</h3>
<p>The method <b>.inc</b> takes an optional parameter 'identifierBase' string <br/> that will let you let your prerelease number as zero-based or one-based. <br/> Set to <b>false</b> to omit the prerelease number altogether. <br/> If you do not specify this parameter, it will default to zero-based.</p> <pre>semver.inc('1.2.3', 'prerelease', 'beta', '1')
// '1.2.4-beta.1'</pre> <pre>semver.inc('1.2.3', 'prerelease', 'beta', false)
// '1.2.4-beta'</pre> <p>command-line example:</p> <pre>$ semver 1.2.3 -i prerelease --preid beta -n 1
1.2.4-beta.1</pre> <pre>$ semver 1.2.3 -i prerelease --preid beta -n false
1.2.4-beta</pre> <h3>Advanced Range Syntax</h3>
<p>Advanced range syntax desugars to primitive comparators in <br/> deterministic ways.</p>
<p>Advanced ranges may be combined in the same way as primitive <br/> comparators using white space or <b>||</b>.</p> <h3>Hyphen Ranges <b>X.Y.Z</b> <b>-</b> <b>A.B.C</b></h3>
<p>Specifies an inclusive set.</p>
 <dl> 
<dt>•</dt> 
<dd><b>1.2.3 - 2.3.4</b> := <b>&gt;=1.2.3 &lt;=2.3.4</b>  </dd>
</dl> <p>If a partial version is provided as the first version in the inclusive <br/> range, then the missing pieces are replaced with zeroes.</p>
 <dl> 
<dt>•</dt> 
<dd><b>1.2 - 2.3.4</b> := <b>&gt;=1.2.0 &lt;=2.3.4</b>  </dd>
</dl> <p>If a partial version is provided as the second version in the <br/> inclusive range, then all versions that start with the supplied parts <br/> of the tuple are accepted, but nothing that would be greater than the <br/> provided tuple parts.</p>
 <ul> <li><b>1.2.3 - 2.3</b> := <b>&gt;=1.2.3 &lt;2.4.0-0</b></li> <li><b>1.2.3 - 2</b> := <b>&gt;=1.2.3 &lt;3.0.0-0</b>  </li>
</ul> <h3>X-Ranges <b>1.2.x</b> <b>1.X</b> <b>1.2.*</b> <b>*</b></h3>
<p>Any of <b>X</b>, <b>x</b>, or <b>*</b> may be used to &quot;stand in&quot; for one of the <br/> numeric values in the <b>[major, minor, patch]</b> tuple.</p>
 <ul> <li><b>*</b> := <b>&gt;=0.0.0</b> (Any non-prerelease version satisfies, unless <br/> <b>includePrerelease</b> is specified, in which case any version at all <br/> satisfies)</li> <li><b>1.x</b> := <b>&gt;=1.0.0 &lt;2.0.0-0</b> (Matching major version)</li> <li><b>1.2.x</b> := <b>&gt;=1.2.0 &lt;1.3.0-0</b> (Matching major and minor versions)  </li>
</ul> <p>A partial version range is treated as an X-Range, so the special <br/> character is in fact optional.</p>
 <ul> <li><b>&quot;&quot;</b> (empty string) := <b>*</b> := <b>&gt;=0.0.0</b></li> <li><b>1</b> := <b>1.x.x</b> := <b>&gt;=1.0.0 &lt;2.0.0-0</b></li> <li><b>1.2</b> := <b>1.2.x</b> := <b>&gt;=1.2.0 &lt;1.3.0-0</b>  </li>
</ul> <h3>Tilde Ranges <b>~1.2.3</b> <b>~1.2</b> <b>~1</b></h3>
<p>Allows patch-level changes if a minor version is specified on the <br/> comparator. Allows minor-level changes if not.</p>
 <ul> <li><b>~1.2.3</b> := <b>&gt;=1.2.3 &lt;1.(2+1).0</b> := <b>&gt;=1.2.3 &lt;1.3.0-0</b></li> <li><b>~1.2</b> := <b>&gt;=1.2.0 &lt;1.(2+1).0</b> := <b>&gt;=1.2.0 &lt;1.3.0-0</b> (Same as <b>1.2.x</b>)</li> <li><b>~1</b> := <b>&gt;=1.0.0 &lt;(1+1).0.0</b> := <b>&gt;=1.0.0 &lt;2.0.0-0</b> (Same as <b>1.x</b>)</li> <li><b>~0.2.3</b> := <b>&gt;=0.2.3 &lt;0.(2+1).0</b> := <b>&gt;=0.2.3 &lt;0.3.0-0</b></li> <li><b>~0.2</b> := <b>&gt;=0.2.0 &lt;0.(2+1).0</b> := <b>&gt;=0.2.0 &lt;0.3.0-0</b> (Same as <b>0.2.x</b>)</li> <li><b>~0</b> := <b>&gt;=0.0.0 &lt;(0+1).0.0</b> := <b>&gt;=0.0.0 &lt;1.0.0-0</b> (Same as <b>0.x</b>)</li> <li><b>~1.2.3-beta.2</b> := <b>&gt;=1.2.3-beta.2 &lt;1.3.0-0</b> Note that prereleases in <br/> the <b>1.2.3</b> version will be allowed, if they are greater than or <br/> equal to <b>beta.2</b>. So, <b>1.2.3-beta.4</b> would be allowed, but <br/> <b>1.2.4-beta.2</b> would not, because it is a prerelease of a <br/> different <b>[major, minor, patch]</b> tuple.  </li>
</ul> <h3>Caret Ranges <b>^1.2.3</b> <b>^0.2.5</b> <b>^0.0.4</b></h3>
<p>Allows changes that do not modify the left-most non-zero element in the <br/> <b>[major, minor, patch]</b> tuple. In other words, this allows patch and <br/> minor updates for versions <b>1.0.0</b> and above, patch updates for <br/> versions <b>0.X &gt;=0.1.0</b>, and <i>no</i> updates for versions <b>0.0.X</b>.</p>
<p>Many authors treat a <b>0.x</b> version as if the <b>x</b> were the major <br/> &quot;breaking-change&quot; indicator.</p>
<p>Caret ranges are ideal when an author may make breaking changes <br/> between <b>0.2.4</b> and <b>0.3.0</b> releases, which is a common practice. <br/> However, it presumes that there will <i>not</i> be breaking changes between <br/> <b>0.2.4</b> and <b>0.2.5</b>. It allows for changes that are presumed to be <br/> additive (but non-breaking), according to commonly observed practices.</p>
 <ul> <li><b>^1.2.3</b> := <b>&gt;=1.2.3 &lt;2.0.0-0</b></li> <li><b>^0.2.3</b> := <b>&gt;=0.2.3 &lt;0.3.0-0</b></li> <li><b>^0.0.3</b> := <b>&gt;=0.0.3 &lt;0.0.4-0</b></li> <li><b>^1.2.3-beta.2</b> := <b>&gt;=1.2.3-beta.2 &lt;2.0.0-0</b> Note that prereleases in <br/> the <b>1.2.3</b> version will be allowed, if they are greater than or <br/> equal to <b>beta.2</b>. So, <b>1.2.3-beta.4</b> would be allowed, but <br/> <b>1.2.4-beta.2</b> would not, because it is a prerelease of a <br/> different <b>[major, minor, patch]</b> tuple.</li> <li><b>^0.0.3-beta</b> := <b>&gt;=0.0.3-beta &lt;0.0.4-0</b> Note that prereleases in the <br/> <b>0.0.3</b> version <i>only</i> will be allowed, if they are greater than or <br/> equal to <b>beta</b>. So, <b>0.0.3-pr.2</b> would be allowed.  </li>
</ul> <p>When parsing caret ranges, a missing <b>patch</b> value desugars to the <br/> number <b>0</b>, but will allow flexibility within that value, even if the <br/> major and minor versions are both <b>0</b>.</p>
 <ul> <li><b>^1.2.x</b> := <b>&gt;=1.2.0 &lt;2.0.0-0</b></li> <li><b>^0.0.x</b> := <b>&gt;=0.0.0 &lt;0.1.0-0</b></li> <li><b>^0.0</b> := <b>&gt;=0.0.0 &lt;0.1.0-0</b>  </li>
</ul> <p>A missing <b>minor</b> and <b>patch</b> values will desugar to zero, but also <br/> allow flexibility within those values, even if the major version is <br/> zero.</p>
 <ul> <li><b>^1.x</b> := <b>&gt;=1.0.0 &lt;2.0.0-0</b></li> <li><b>^0.x</b> := <b>&gt;=0.0.0 &lt;1.0.0-0</b>  </li>
</ul> <h3>Range Grammar</h3>
<p>Putting all this together, here is a Backus-Naur grammar for ranges, <br/> for the benefit of parser authors:</p> <pre>range-set  ::= range ( logical-or range ) *
logical-or ::= ( ' ' ) * '||' ( ' ' ) *
range      ::= hyphen | simple ( ' ' simple ) * | ''
hyphen     ::= partial ' - ' partial
simple     ::= primitive | partial | tilde | caret
primitive  ::= ( '&lt;' | '&gt;' | '&gt;=' | '&lt;=' | '=' ) partial
partial    ::= xr ( '.' xr ( '.' xr qualifier ? )? )?
xr         ::= 'x' | 'X' | '*' | nr
nr         ::= '0' | ['1'-'9'] ( ['0'-'9'] ) *
tilde      ::= '~' partial
caret      ::= '^' partial
qualifier  ::= ( '-' pre )? ( '+' build )?
pre        ::= parts
build      ::= parts
parts      ::= part ( '.' part ) *
part       ::= nr | [-0-9A-Za-z]+</pre> <h2>Functions</h2>
<p>All methods and classes take a final <b>options</b> object argument. All <br/> options in this object are <b>false</b> by default. The options supported <br/> are:</p>
 <ul> <li><b>loose</b>: Be more forgiving about not-quite-valid semver strings. <br/> (Any resulting output will always be 100% strict compliant, of <br/> course.) For backwards compatibility reasons, if the <b>options</b> <br/> argument is a boolean value instead of an object, it is interpreted <br/> to be the <b>loose</b> param.</li> <li><b>includePrerelease</b>: Set to suppress the <a href="https://github.com/npm/node-semver#prerelease-tags"><i>default</i> behavior</a> of <br/> excluding prerelease tagged versions from ranges unless they are <br/> explicitly opted into.  </li>
</ul> <p>Strict-mode Comparators and Ranges will be strict about the SemVer <br/> strings that they parse.</p>
 <ul> <li><b>valid(v)</b>: Return the parsed version, or null if it's not valid.</li> <li><b>inc(v, releaseType, options, identifier, identifierBase)</b>: <br/> Return the version incremented by the release <br/> type (<b>major</b>, <b>premajor</b>, <b>minor</b>, <b>preminor</b>, <b>patch</b>, <br/> <b>prepatch</b>, <b>prerelease</b>, or <b>release</b>), or null if it's not valid</li>
</ul> <ul> <li><b>premajor</b> in one call will bump the version up to the next major <br/> version and down to a prerelease of that major version. <br/> <b>preminor</b>, and <b>prepatch</b> work the same way.</li> <li>If called from a non-prerelease version, <b>prerelease</b> will work the <br/> same as <b>prepatch</b>. It increments the patch version and then makes a <br/> prerelease. If the input version is already a prerelease it simply <br/> increments it.</li> <li><b>release</b> will remove any prerelease part of the version.</li> <li><b>identifier</b> can be used to prefix <b>premajor</b>, <b>preminor</b>, <br/> <b>prepatch</b>, or <b>prerelease</b> version increments. <b>identifierBase</b> <br/> is the base to be used for the <b>prerelease</b> identifier.  </li>
</ul> <ul> <li><b>prerelease(v)</b>: Returns an array of prerelease components, or null <br/> if none exist. Example: <b>prerelease('1.2.3-alpha.1') -&gt; ['alpha', 1]</b></li> <li><b>major(v)</b>: Return the major version number.</li> <li><b>minor(v)</b>: Return the minor version number.</li> <li><b>patch(v)</b>: Return the patch version number.</li> <li><b>intersects(r1, r2, loose)</b>: Return true if the two supplied ranges <br/> or comparators intersect.</li> <li><b>parse(v)</b>: Attempt to parse a string as a semantic version, returning either <br/> a <b>SemVer</b> object or <b>null</b>.  </li>
</ul> <h3>Comparison</h3> <ul> <li><b>gt(v1, v2)</b>: <b>v1 &gt; v2</b></li> <li><b>gte(v1, v2)</b>: <b>v1 &gt;= v2</b></li> <li><b>lt(v1, v2)</b>: <b>v1 &lt; v2</b></li> <li><b>lte(v1, v2)</b>: <b>v1 &lt;= v2</b></li> <li><b>eq(v1, v2)</b>: <b>v1 == v2</b> This is true if they're logically equivalent, <br/> even if they're not the same string. You already know how to <br/> compare strings.</li> <li><b>neq(v1, v2)</b>: <b>v1 != v2</b> The opposite of <b>eq</b>.</li> <li><b>cmp(v1, comparator, v2)</b>: Pass in a comparison string, and it'll call <br/> the corresponding function above. <b>&quot;===&quot;</b> and <b>&quot;!==&quot;</b> do simple <br/> string comparison, but are included for completeness. Throws if an <br/> invalid comparison string is provided.</li> <li><b>compare(v1, v2)</b>: Return <b>0</b> if <b>v1 == v2</b>, or <b>1</b> if <b>v1</b> is greater, or <b>-1</b> if <br/> <b>v2</b> is greater. Sorts in ascending order if passed to <b>Array.sort()</b>.</li> <li><b>rcompare(v1, v2)</b>: The reverse of <b>compare</b>. Sorts an array of versions <br/> in descending order when passed to <b>Array.sort()</b>.</li> <li><b>compareBuild(v1, v2)</b>: The same as <b>compare</b> but considers <b>build</b> when two versions <br/> are equal. Sorts in ascending order if passed to <b>Array.sort()</b>.</li> <li><b>compareLoose(v1, v2)</b>: Short for <b>compare(v1, v2, { loose: true })</b>.</li> <li><b>diff(v1, v2)</b>: Returns the difference between two versions by the release type <br/> (<b>major</b>, <b>premajor</b>, <b>minor</b>, <b>preminor</b>, <b>patch</b>, <b>prepatch</b>, or <b>prerelease</b>), <br/> or null if the versions are the same.  </li>
</ul> <h3>Sorting</h3> <ul> <li><b>sort(versions)</b>: Returns a sorted array of versions based on the <b>compareBuild</b> <br/> function.</li> <li><b>rsort(versions)</b>: The reverse of <b>sort</b>. Returns an array of versions based on <br/> the <b>compareBuild</b> function in descending order.  </li>
</ul> <h3>Comparators</h3> <dl> 
<dt>•</dt> 
<dd><b>intersects(comparator)</b>: Return true if the comparators intersect  </dd>
</dl> <h3>Ranges</h3> <ul> <li><b>validRange(range)</b>: Return the valid range or null if it's not valid.</li> <li><b>satisfies(version, range)</b>: Return true if the version satisfies the <br/> range.</li> <li><b>maxSatisfying(versions, range)</b>: Return the highest version in the list <br/> that satisfies the range, or <b>null</b> if none of them do.</li> <li><b>minSatisfying(versions, range)</b>: Return the lowest version in the list <br/> that satisfies the range, or <b>null</b> if none of them do.</li> <li><b>minVersion(range)</b>: Return the lowest version that can match <br/> the given range.</li> <li><b>gtr(version, range)</b>: Return <b>true</b> if the version is greater than all the <br/> versions possible in the range.</li> <li><b>ltr(version, range)</b>: Return <b>true</b> if the version is less than all the <br/> versions possible in the range.</li> <li><b>outside(version, range, hilo)</b>: Return true if the version is outside <br/> the bounds of the range in either the high or low direction. The <br/> <b>hilo</b> argument must be either the string <b>'&gt;'</b> or <b>'&lt;'</b>. (This is <br/> the function called by <b>gtr</b> and <b>ltr</b>.)</li> <li><b>intersects(range)</b>: Return true if any of the range comparators intersect.</li> <li><b>simplifyRange(versions, range)</b>: Return a &quot;simplified&quot; range that <br/> matches the same items in the <b>versions</b> list as the range specified. Note <br/> that it does <i>not</i> guarantee that it would match the same versions in all <br/> cases, only for the set of versions provided. This is useful when <br/> generating ranges by joining together multiple versions with <b>||</b> <br/> programmatically, to provide the user with something a bit more <br/> ergonomic. If the provided range is shorter in string-length than the <br/> generated range, then that is returned.</li> <li><b>subset(subRange, superRange)</b>: Return <b>true</b> if the <b>subRange</b> range is <br/> entirely contained by the <b>superRange</b> range.  </li>
</ul> <p>Note that, since ranges may be non-contiguous, a version might not be <br/> greater than a range, less than a range, <i>or</i> satisfy a range! For <br/> example, the range <b>1.2 &lt;1.2.9 || &gt;2.0.0</b> would have a hole from <b>1.2.9</b> <br/> until <b>2.0.0</b>, so version <b>1.2.10</b> would not be greater than the <br/> range (because <b>2.0.1</b> satisfies, which is higher), nor less than the <br/> range (since <b>1.2.8</b> satisfies, which is lower), and it also does not <br/> satisfy the range.</p>
<p>If you want to know if a version satisfies or does not satisfy a <br/> range, use the <b>satisfies(version, range)</b> function.</p> <h3>Coercion</h3> <dl> 
<dt>•</dt> 
<dd><b>coerce(version, options)</b>: Coerces a string to semver if possible  </dd>
</dl> <p>This aims to provide a very forgiving translation of a non-semver string to <br/> semver. It looks for the first digit in a string and consumes all <br/> remaining characters which satisfy at least a partial semver (e.g., <b>1</b>, <br/> <b>1.2</b>, <b>1.2.3</b>) up to the max permitted length (256 characters). Longer <br/> versions are simply truncated (<b>4.6.3.9.2-alpha2</b> becomes <b>4.6.3</b>). All <br/> surrounding text is simply ignored (<b>v3.4 replaces v3.3.1</b> becomes <br/> <b>3.4.0</b>). Only text which lacks digits will fail coercion (<b>version one</b> <br/> is not valid). The maximum length for any semver component considered for <br/> coercion is 16 characters; longer components will be ignored <br/> (<b>10000000000000000.4.7.4</b> becomes <b>4.7.4</b>). The maximum value for any <br/> semver component is <b>Number.MAX_SAFE_INTEGER || (2**53 - 1)</b>; higher value <br/> components are invalid (<b>9999999999999999.4.7.4</b> is likely invalid).</p>
<p>If the <b>options.rtl</b> flag is set, then <b>coerce</b> will return the right-most <br/> coercible tuple that does not share an ending index with a longer coercible <br/> tuple. For example, <b>1.2.3.4</b> will return <b>2.3.4</b> in rtl mode, not <br/> <b>4.0.0</b>. <b>1.2.3/4</b> will return <b>4.0.0</b>, because the <b>4</b> is not a part of <br/> any other overlapping SemVer tuple.</p>
<p>If the <b>options.includePrerelease</b> flag is set, then the <b>coerce</b> result will contain <br/> prerelease and build parts of a version. For example, <b>1.2.3.4-rc.1+rev.2</b> <br/> will preserve prerelease <b>rc.1</b> and build <b>rev.2</b> in the result.</p> <h3>Clean</h3> <dl> 
<dt>•</dt> 
<dd><b>clean(version)</b>: Clean a string to be a valid semver if possible  </dd>
</dl> <p>This will return a cleaned and trimmed semver version. If the provided <br/> version is not valid a null will be returned. This does not work for <br/> ranges.</p>
<p>ex.</p>
 <ul> <li><b>s.clean(' = v 2.1.5foo')</b>: <b>null</b></li> <li><b>s.clean(' = v 2.1.5foo', { loose: true })</b>: <b>'2.1.5-foo'</b></li> <li><b>s.clean(' = v 2.1.5-foo')</b>: <b>null</b></li> <li><b>s.clean(' = v 2.1.5-foo', { loose: true })</b>: <b>'2.1.5-foo'</b></li> <li><b>s.clean('=v2.1.5')</b>: <b>'2.1.5'</b></li> <li><b>s.clean(' =v2.1.5')</b>: <b>'2.1.5'</b></li> <li><b>s.clean(' 2.1.5 ')</b>: <b>'2.1.5'</b></li> <li><b>s.clean('~1.0.0')</b>: <b>null</b>  </li>
</ul> <h2>Constants</h2>
<p>As a convenience, helper constants are exported to provide information about what <b>node-semver</b> supports:</p> <h3><b>RELEASE_TYPES</b></h3> <ul> <li>major</li> <li>premajor</li> <li>minor</li> <li>preminor</li> <li>patch</li> <li>prepatch</li> <li>prerelease  </li>
</ul> <pre>const semver = require('semver');
if (semver.RELEASE_TYPES.includes(arbitraryUserInput)) {
  console.log('This is a valid release type!');
} else {
  console.warn('This is NOT a valid release type!');
}</pre> <h3><b>SEMVER_SPEC_VERSION</b></h3>
<p>2.0.0</p> <pre>const semver = require('semver');
console.log('We are currently using the semver specification version:', semver.SEMVER_SPEC_VERSION);</pre> <h2>Exported Modules</h2>
<p>&lt;!-- TODO: Make sure that all of these items are documented (classes aren't, eg), and then pull the module name into the documentation for that specific thing. --&gt;.P You may pull in just the part of this semver utility that you need if you <br/> are sensitive to packing and tree-shaking concerns. The main <br/> <b>require('semver')</b> export uses getter functions to lazily load the parts <br/> of the API that are used.</p>
<p>The following modules are available:</p>
 <ul> <li><b>require('semver')</b></li> <li><b>require('semver/classes')</b></li> <li><b>require('semver/classes/comparator')</b></li> <li><b>require('semver/classes/range')</b></li> <li><b>require('semver/classes/semver')</b></li> <li><b>require('semver/functions/clean')</b></li> <li><b>require('semver/functions/cmp')</b></li> <li><b>require('semver/functions/coerce')</b></li> <li><b>require('semver/functions/compare')</b></li> <li><b>require('semver/functions/compare-build')</b></li> <li><b>require('semver/functions/compare-loose')</b></li> <li><b>require('semver/functions/diff')</b></li> <li><b>require('semver/functions/eq')</b></li> <li><b>require('semver/functions/gt')</b></li> <li><b>require('semver/functions/gte')</b></li> <li><b>require('semver/functions/inc')</b></li> <li><b>require('semver/functions/lt')</b></li> <li><b>require('semver/functions/lte')</b></li> <li><b>require('semver/functions/major')</b></li> <li><b>require('semver/functions/minor')</b></li> <li><b>require('semver/functions/neq')</b></li> <li><b>require('semver/functions/parse')</b></li> <li><b>require('semver/functions/patch')</b></li> <li><b>require('semver/functions/prerelease')</b></li> <li><b>require('semver/functions/rcompare')</b></li> <li><b>require('semver/functions/rsort')</b></li> <li><b>require('semver/functions/satisfies')</b></li> <li><b>require('semver/functions/sort')</b></li> <li><b>require('semver/functions/valid')</b></li> <li><b>require('semver/ranges/gtr')</b></li> <li><b>require('semver/ranges/intersects')</b></li> <li><b>require('semver/ranges/ltr')</b></li> <li><b>require('semver/ranges/max-satisfying')</b></li> <li><b>require('semver/ranges/min-satisfying')</b></li> <li><b>require('semver/ranges/min-version')</b></li> <li><b>require('semver/ranges/outside')</b></li> <li><b>require('semver/ranges/simplify')</b></li> <li><b>require('semver/ranges/subset')</b></li> <li><b>require('semver/ranges/to-comparators')</b></li> <li><b>require('semver/ranges/valid')</b>  </li>
</ul>
