---
title: "glab-release-create(1)"
name: "glab-release-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-release-create/"
description: "glab-release-create – Create a new GitLab release, or update an existing one."
---

<p>glab-release-create – Create a new GitLab release, or update an existing one.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab release create [...] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new release, or update an existing GitLab release, for a repository. Requires the Developer role or higher.</p>

<p>An existing release is updated with the new information you provide.</p>

<p>To create a release from an annotated Git tag, first create one locally with Git, push the tag to GitLab, then run this command.</p>

<p>If the Git tag you specify doesn't exist, the release is created from the latest state of the default branch, and tagged with the tag name you specify.</p>

<p>To override this behavior, use <b>--ref</b>. The <b>ref</b> can be a commit SHA, another tag name, or a branch name.</p>

<p>To fetch the new tag locally after the release, run <b>git fetch --tags origin</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--assets-links</b>=&quot;&quot; 	'JSON' string representation of assets links, like <b>--assets-links='[{&quot;name&quot;: &quot;Asset1&quot;, &quot;url&quot;:&quot;https://&lt;domain&gt;/some/location/1&quot;, &quot;link_type&quot;: &quot;other&quot;, &quot;direct_asset_path&quot;: &quot;path/to/file&quot;}]'.</b></p>

<p><b>-m</b>, <b>--milestone</b>=[] 	The title of each milestone the release is associated with.</p>

<p><b>-n</b>, <b>--name</b>=&quot;&quot; 	The release name or title.</p>

<p><b>--no-close-milestone</b>[=false] 	Prevent closing milestones after creating the release.</p>

<p><b>--no-update</b>[=false] 	Prevent updating the existing release.</p>

<p><b>-N</b>, <b>--notes</b>=&quot;&quot; 	The release notes or description. You can use Markdown.</p>

<p><b>-F</b>, <b>--notes-file</b>=&quot;&quot; 	Read release notes 'file'. Specify '-' as the value to read from stdin.</p>

<p><b>--publish-to-catalog</b>[=false] 	[EXPERIMENTAL] Publish the release to the GitLab CI/CD catalog.</p>

<p><b>-r</b>, <b>--ref</b>=&quot;&quot; 	If the specified tag doesn't exist, the release is created from ref and tagged with the specified tag name. It can be a commit SHA, another tag name, or a branch name.</p>

<p><b>-D</b>, <b>--released-at</b>=&quot;&quot; 	The 'date' when the release was ready. Defaults to the current datetime. Expects ISO 8601 format (2019-03-15T08:00:00Z).</p>

<p><b>-T</b>, <b>--tag-message</b>=&quot;&quot; 	Message to use if creating a new annotated tag.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

<p><b>-R</b>, <b>--repo</b>=&quot;&quot; 	Select another repository. Can use either <b>OWNER/REPO</b> or <b>GROUP/NAMESPACE/REPO</b> format. Also accepts full URL or Git URL.</p>

 <h2>EXAMPLE</h2>
<pre># Create a release interactively
$ glab release create v1.0.1
# Create a release non-interactively by specifying a note
$ glab release create v1.0.1 --notes &quot;bugfix release&quot;
# Use release notes from a file
$ glab release create v1.0.1 -F changelog.md
# Upload a release asset with a display name (type will default to 'other')
$ glab release create v1.0.1 '/path/to/asset.zip#My display label'
# Upload a release asset with a display name and type
$ glab release create v1.0.1 '/path/to/asset.png#My display label#image'
# Upload all assets in a specified folder (types default to 'other')
$ glab release create v1.0.1 ./dist/*
# Upload all tarballs in a specified folder (types default to 'other')
$ glab release create v1.0.1 ./dist/*.tar.gz
# Create a release with assets specified as JSON object
$ glab release create v1.0.1 --assets-links='
  [
    {
      &quot;name&quot;: &quot;Asset1&quot;,
      &quot;url&quot;:&quot;https://&lt;domain&gt;/some/location/1&quot;,
      &quot;link_type&quot;: &quot;other&quot;,
      &quot;direct_asset_path&quot;: &quot;path/to/file&quot;
    }
  ]'
# [EXPERIMENTAL] Create a release and publish it to the GitLab CI/CD catalog
# Requires the feature flag `ci_release_cli_catalog_publish_option` to be enabled
# for this project in your GitLab instance. Do NOT run this manually. Use it as part
# of a CI/CD pipeline with the &quot;release&quot; keyword:
#
# - The API endpoint accepts only &quot;CI_JOB_TOKEN&quot; as the authentication token.
# - It retrieves components from the current repository by searching for
#   `yml` files within the &quot;templates&quot; directory and its subdirectories.
# - It fails if the feature flag `ci_release_cli_catalog_publish_option`
#   is not enabled for this project in your GitLab instance.
# Components can be defined:
# - In single files ending in `.yml` for each component, like `templates/secret-detection.yml`.
# - In subdirectories containing `template.yml` files as entry points,
#   for components that bundle together multiple related files. For example,
#   `templates/secret-detection/template.yml`.
$ glab release create v1.0.1 --publish-to-catalog
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-release(1)</b></p>
