# Future third-party source release process

This process prepares a later ParseYourRFP third-party source release. It
does not publish anything automatically. Product Manager approval is
required before any commit, tag, push, or GitHub release.

## 1. Generate version-specific materials

From the private ParseYourRFP project, generate the approved third-party
materials for the new application version:

- corresponding-source archives and pinned hashes
- Windows patches and native relinking libraries
- `MANIFEST.json`
- standalone rebuild instructions and helper
- third-party notices and license texts
- public CycloneDX SBOM

Keep the private project and this public repository separate.

## 2. Validate licensing and archive integrity

Before any public copy is prepared:

- verify every archive hash and size against the version manifest
- verify the standalone rebuild materials against the retained archives
- generate and schema-validate the public component SBOM
- run the release licensing checks for notices, source offer, and SBOM

Do not proceed if any licensing blocker or hash mismatch remains.

## 3. Prepare the public repository files

Add a new directory `releases/<version>/` containing only approved
third-party documentation and small supporting files:

- version README
- source offer and relinking notes
- `MANIFEST.json`
- rebuild instructions and standalone helper
- notices, license texts, and public SBOM

Do not replace or delete earlier `releases/<version>/` directories.
Historical releases remain in the repository and in their GitHub releases.

Update the root README release table with the new version, tag, and GitHub
release name.

## 4. Stage release assets outside Git

Copy the large archives and the matching small release files to an
unpublished staging directory outside both Git repositories. Do not add
`*.tar.gz`, `*.tar.xz`, or `*.zip` archives to Git.

Verify the staged archive hashes again against `MANIFEST.json`.

## 5. Confidentiality review

Inspect every proposed public file, script, and archive. Exclude:

- ParseYourRFP proprietary source code or compiled application modules
- License Manager materials
- internal compliance reports and file-level integrity inventories
- private repository paths and local user-profile paths
- private signing keys, credentials, license keys, and secrets
- internal business or intellectual-property documentation

Confirm that the rebuild helper and instructions can be used with only the
public release materials and documented build prerequisites.

## 6. Manual Product Manager publication

After review and approval, the Product Manager may:

1. Commit the public repository documentation and small version files.
2. Push the commit.
3. Create an annotated tag `v<version>` that matches the ParseYourRFP
   version.
4. Create a GitHub release for that tag.
5. Upload the staged release assets.
6. Confirm that the published asset hashes match the approved manifest.

Do not create tags or GitHub releases from an automated job. Do not publish
a version whose tag, documentation directory, and release assets do not
match.

## 7. Preserve history

Never delete a published corresponding-source release to make room for a
later version. Recipients of an earlier ParseYourRFP version must still be
able to obtain the matching third-party source.
