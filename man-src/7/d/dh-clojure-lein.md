---
title: "dh-clojure-lein(7)"
name: "dh-clojure-lein"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dh-clojure-lein/"
description: "dh-clojure-lein – Debhelper support for Leiningen projects"
---

<p>dh-clojure-lein – Debhelper support for Leiningen projects</p> <h2>DESCRIPTION</h2>
<p>Support for Leiningen projects consists of a Debhelper build system, available via the <b>dh</b> <b>--buildsystem</b> argument, and support for automatic and customizable adjustments to projects.</p>
<p>Currently under development, and should not be considered stable until (at least) the dh-clojure major version is no longer 0 and this notice changes.</p> <h2>USAGE</h2> <h3>Buildsystem</h3>
<p>The build system is designed to facilitate packaging Leiningen-based Clojure projects for Debian, and can be activated by passing the <b>--buildsystem=leiningen</b> option to <b>dh</b>:</p>

<pre> %:
    dh $@ --buildsystem=leiningen
</pre>
<p>It takes action during these debhelper stages:</p>
<dl> 
<dt><b>configure</b></dt> 
<dd>Sets up a debian/dh-clojure/tmp/maven-repo symlink pointing to /usr/share/maven-repo for use by lein as a :local-repo.</dd> 
<dt><b>build</b></dt> 
<dd>Creates a debian/dh-clojure/tmp/pom.xml for use in the debian/PACKAGENAME.poms file (which it also creates), and it creates an unversioned symlink in target/ for the jar.</dd> 
<dt><b>install</b></dt> 
<dd>Calls helpers from the <b>maven-repo-helper</b> package to install the built jars into /usr/share/java and poms and jar symlinks in /usr/share/maven-repo and generate the ${maven:Depends} substitution variable.</dd> 
<dt><b>test</b></dt> 
<dd>Runs &quot;lein test&quot;.</dd> 
<dt><b>clean</b></dt> 
<dd>Runs &quot;lein clean&quot; and cleans up after the previous steps.</dd>
</dl> <h3>Project Adjustment (middleware)</h3>
<p>The Leiningen <i>project.clj</i> will be automatically adjusted by the buildsystem (see above). By default, it will set all of the dependency versions in the project to &quot;debian&quot;, excepting &quot;org.clojure/clojure&quot;, which will be set to &quot;1.x&quot;.</p>
<p>The project adjustments may be customized by code in an optional <i>debian/dh-clojure-lein.clj</i> file. That file may define an &quot;dh-clj-adjust-project&quot; function which will be invoked like this:</p>

<pre>  (dh-clj-adjust-project get-project when ...)
</pre>
<p>The first argument is a function that returns the Leiningen project map. The second argument indicates the current point in the project build sequence. At the moment it will be &quot;:before-plugins&quot; or &quot;:after-middleware&quot;, but to allow for future changes, unexpected values should be ignored, as should additional arguments. &quot;dh-clj-adjust-project&quot; must return the &quot;(get-project)&quot; map after any adjusments. See EXAMPLES below.</p>
<p>An &quot;:after-middleware&quot; call can assume that the project map has been adjusted by a preceding &quot;:before-plugins&quot; call, and a call for a given keyword may be made more than once, so any actions must be repeatable.</p>
<p>When making dependency adjustments, any changes to &quot;:plugins&quot; should be done during &quot;:before-plugins&quot; invocations, and other dependency changes should normally be made during &quot;:after-middleware&quot; invocations.</p>
<p>Note that all definition names starting with &quot;dh-clj&quot; are reserved by dh-clojure-lein.</p>
<p>In the project map passed to &quot;dh-clj-adjust-project&quot; the values of the dependency-related entries &quot;:dependencies&quot;, &quot;:managed-dependencies&quot;, and &quot;:plugins&quot; are not dependency vectors (as in <i>project.clj</i>), but are in leiningen's dependency *map* format, which is more suitable for manipulation. For example</p>

<pre>  [[org.clojure/clojure &quot;42.x&quot;]]
</pre>
<p>is represented as</p>

<pre>  {{:group-id &quot;org.clojure&quot;, :artifact-id &quot;clojure&quot;}
   {:artifact-id &quot;clojure&quot;, :group-id &quot;org.clojure&quot;, :version &quot;42.x&quot;}}
</pre>
<p>Though in most cases, this won't be important because the following client functions (defined in &quot;debian.dh-clojure-lein.client&quot;) handle the common project manipulations (see the EXAMPLES section below). Note that only the public functions in &quot;client&quot; are part of the stable API. Other functions in dh-clojure-lein should not be invoked via &quot;dh-clojure-lein.clj&quot;.</p>
<dl> 
<dt>(add-dep DEP-MAP DEP-SPEC)</dt> 
<dd>Adds the dependency specified by DEP-SPEC (the dependency must not be present in the original project).</dd> 
<dt>(del-dep DEP-MAP DEP-KEY)</dt> 
<dd>Removes the dependency specified by DEP-KEY (the dependency must be present in the original project).</dd> 
<dt>(set-dep DEP-MAP DEP-KEY FIELD VALUE)</dt> 
<dd>Sets the specified FIELD (&quot;:version&quot; or &quot;:exclusions&quot;) of the dependency specified by DEP-VEC to the given value (the dependency must be present in the original project). Setting &quot;:exclusions&quot; to &quot;nil&quot; will remove all exclusions from the dependency.</dd> 
<dt>(get-dep DEP-MAP DEP-SPEC [default])</dt> 
<dd>Behaves exactly like &quot;clojure.core/get&quot;, returning the &quot;{:group-id ...}&quot; map in DEP-MAP, if any.</dd>
</dl>
<p>A <i>DEP-KEY</i> is the subset of a lein project dependency vector that uniquely identifies a dependency, either a symbol like &quot;org.clojure/tools.cli&quot; or a a lein project dependency vector starting with that symbol, optionally followed by a &quot;:classifier&quot;, and/or &quot;:extension&quot;, for example &quot;[org.clojure/tools.cli :classifier &quot;test&quot;]&quot;.</p>
<p>A <i>DEP-SPEC</i>s is a lein project dependency vector with the exception that it may omit the version, for example &quot;[org.clojure/tools.cli &quot;1.x&quot;]&quot; or &quot;[org.clojure/tools.cli :classifier &quot;test&quot;]&quot;.</p>
<p>Note that unless otherwise specified, the default value for all dependencies will be set to either &quot;debian&quot;, or for &quot;org.clojure/clojure&quot;, to &quot;1.x&quot;.</p>
<p>Some adjustments should only apply when specific profiles are active, for example, removing a dependency in a test profile. The active profile(s) can be investigated via</p>
<dl> 
<dt>(active-profiles PROJECT)</dt> 
<dd>Returns a sequence of the active profiles like &quot;(:base :system :user :provided :dev)&quot;. So to check whether the &quot;:test&quot; profile is active: &quot;(some #{:test} (active-profiles PROJECT))&quot;.</dd>
</dl>
<p>Emacs clojure-mode and paredit (via elpa-clojure-mode and elpa-paredit in Debian) can be quite helpful if you're editing a lot of these files. They provide automatic indentation, highlighting, structural editing, etc.</p> <h2>EXAMPLES</h2> <h3>Project adjustments</h3>
<p>See the Clojure API &lt;https://clojure.github.io/clojure/clojure.core-api.html#clojure.core&gt; for documentation of specific calls like &quot;assoc&quot;, &quot;update&quot;, and &quot;-&gt;&quot;.</p>
<p>Remove a plugin:</p>

<pre> (require '[debian.dh-clojure-lein.client :as deb])
 (defn dh-clj-adjust-project [get-project when &amp; _]
   (if-not (= when :before-plugins)
     (get-project)
     (update (get-project) :plugins deb/del-dep 'lein-pprint)))
</pre>
<p>Adjust dependency:</p>

<pre> (require '[debian.dh-clojure-lein.client :as deb])
 (defn dh-clj-adjust-project [get-project when &amp; _]
   (if (= when :after-middleware)
     (update (get-project) :dependencies deb/set-dep 'y :version &quot;5.x&quot;))
     (get-project))
</pre>
<p>Adjust more dependencies:</p>

<pre> (require '[debian.dh-clojure-lein.client :as deb])
 (defn adjust-deps [deps]
   (-&gt; deps
       (deb/add-dep '[w &quot;1.x&quot;])
       (deb/add-dep 'org.clojure/core.match)
       (deb/del-dep 'murphy)
       (deb/set-dep 'y :version &quot;5.x&quot;)
       (deb/set-dep 'y :exclusions nil) ;; delete exclusions
       (deb/set-dep '[x/y :classifier &quot;test&quot;] :version &quot;5.x&quot;)))
 (defn dh-clj-adjust-project [get-project when &amp; _]
   (if (= when :after-middleware)
     (update (get-project) :dependencies adjust-deps)
     (get-project)))
</pre>
<p>Equivalently:</p>

<pre> (require '[debian.dh-clojure-lein.client :as deb])
 (defn dh-clj-adjust-project [get-project when &amp; _]
   (if-not (= when :after-middleware)
     (get-project)
     (-&gt; (get-project)
         (assoc :version &quot;11.x&quot;)
         (update :dependencies deb/add-dep '[w &quot;1.x&quot;])
         (update :dependencies deb/add-dep 'org.clojure/core.match)
         (update :dependencies deb/del-dep 'murphy)
         (update :dependencies deb/set-dep 'y :version &quot;5.x&quot;)
         (update :dependencies deb/set-dep '[x/y :classifier &quot;test&quot;] :version &quot;5.x&quot;))))
</pre>
<p>Make profile-specific adjustments:</p>

<pre> (require '[debian.dh-clojure-lein.client :as deb])
 (defn adjust-deps [deps proj]
   (let [test? (some #{:test} (deb/active-profiles proj))
         dev? (some #{:dev} (deb/active-profiles proj))]
     (cond-&gt; deps
       true (deb/add-dep '[w &quot;1.x&quot;])
       dev? (deb/add-dep 'a/b)
       test? (deb/del-dep 'murphy)
       true (deb/set-dep 'x :version &quot;5.x&quot;)
       true (deb/set-dep '[x/y :classifier &quot;test&quot;] :version &quot;5.x&quot;))))
 (defn dh-clj-adjust-project [get-project when &amp; _]
   (let [proj (get-project)]
     (if (= when :after-middleware)
       (update proj :dependencies adjust-deps proj)
       proj)))
</pre>
<p>Equivalently:</p>

<pre> (require '[debian.dh-clojure-lein.client
            :refer [active-profiles add-dep set-dep]])
 (defn fix-shared [deps]
   (-&gt; %
       (add-dep '[w &quot;1.x&quot;])
       (set-dep 'x :version &quot;5.x&quot;)
       (set-dep '[x/y :classifier &quot;test&quot;] :version &quot;5.x&quot;)))
 (defn adjust-deps [deps proj]
   (let [test? (some #{:test} (active-profiles proj))
         dev? (some #{:dev} (active-profiles proj)])
     (cond
       test? (-&gt; deps fix-shared (add-dep 'a/b))
       dev? (-&gt; deps fix-shared (del-dep 'murphy))
       :else (fix-shared deps))))
 (defn dh-clj-adjust-project [get-project when &amp; _]
   (let [proj (get-project)]
     (if (= when :after-middleware)
       (update proj :dependencies adjust-deps proj)
       proj)))
</pre>
<p>Remove a dependency that might not exist:</p>

<pre>  (cond-&gt; deps
    ...
    (deb/get-dep deps 'x/y) (deb/del-dep 'x/y)
    ...)
</pre>
<p>For debugging, you can use Clojure's existing print statements, for example:</p>

<pre>  (prn :active (active-profiles))
</pre>
<p>And for more readable output that can be inserted directly into the threading forms (e.g. &quot;-&gt;&quot; and &quot;-&gt;&lt;gt&quot;&gt;), you can do something like this:</p>

<pre>  (require 'clojure.pprint)
  (defn spy&gt; [x tag]
    (binding [*out* *err*] (clojure.pprint/pprint [tag x]))
    x)
  (defn spy&gt;&gt; [tag x]
    (binding [*out* *err*] (clojure.pprint/pprint [tag x]))
    x)
 ...
 (defn fix-shared [deps]
   (-&gt; %
       (add-dep '[w &quot;1.x&quot;])
       (spy&gt; :after-w)
       (set-dep 'x :version &quot;5.x&quot;)
       (spy&gt; :after-version)
       (set-dep '[x/y :classifier &quot;test&quot;] :version &quot;5.x&quot;)))
</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DH_CLOJURE_INSTALL_TEST_JAR</b></dt> 
<dd>If the project is built to generate a &quot;test&quot; jar artifact, setting this environment variable to &quot;true&quot; will instruct dh-clojure to include it in the package</dd> 
<dt><b>DH_CLOJURE_LEIN_CREATE_MAVEN_REPO</b> (internal)</dt> 
<dd>During testing this is set in the environment, and when set, causes the buildsystem to use the value as the command to create the &quot;debian/dh-clojure/tmp/maven-repo&quot;. This is used to provide a writable &quot;maven-repo&quot; instead of the normal symlink to &quot;/usr/share/...&quot;.</dd> 
<dt><b>DH_CLOJURE_LEIN_BUILD</b> (internal)</dt> 
<dd>During the build, this is set to &quot;true&quot; in &quot;lein&quot;'s environment, and when that's the case and dh-clojure is installed, Debian's &quot;lein&quot; will invoke &quot;debian.dh-clojure-lein/adjust-project&quot; at various points during the build to allow the calls to &quot;dh-clj-adjust-project&quot; described above. <p>Since Debian might not package some of the plugins, or might package versions that differ from those specified in <i>project.clj</i> adjustments must be made before Leiningen attempts to find them. That means that they cannot be handled by a dh-clojure-lein middleware (e.g. a plugin).</p> </dd> 
<dt><b>DH_CLOJURE_USJ_NAME</b></dt> 
<dd>By default, the buildsystem will use the project name as the &quot;usj-name&quot; when writing out the package &quot;.poms&quot; file. This is the filename for the jar that gets installed under &quot;/usr/share/java&quot;. <p>In some cases, two Java/Clojure projects share the same name, so this can lead to package conflicts. In order to work around this, the &quot;DH_CLOJURE_USJ_NAME&quot; environment variable can be used to override the &quot;usj-name&quot;.</p> </dd> 
<dt><b>LEIN_HOME</b> (internal)</dt> 
<dd>&quot;LEIN_HOME&quot; is set to &quot;$(pwd)/debian/dh-clojure/tmp/lein-home&quot; in the environment during the build.</dd> 
<dt><b>LEIN_OFFLINE</b> (internal)</dt> 
<dd>During the build, &quot;LEIN_OFFLINE&quot; is set to &quot;true&quot; in the environment to ensure that &quot;lein&quot; doesn't attempt to retrieve any dependencies from the network</dd>
</dl> <h2>FILES</h2>
<p><i>debian/dh-clojure-lein.clj</i></p> <h2>SEE ALSO</h2>
<p><b>dh-clojure</b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>lein</b>(1), and &lt;https://clojure.github.io/clojure/clojure.core-api.html&gt;</p>
