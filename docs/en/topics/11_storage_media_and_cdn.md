# 11. Storage, Media, and CDN

File systems are easy to underestimate. After users upload avatars, contracts, invoices, videos, images, exports, and digital products, you own permissions, backups, deletion, caching, scanning, conversion, and download experience. Object storage and CDNs save infrastructure time but do not decide who may access a file or how long it should remain.

## 11.1 Object Storage and File Systems

Object storage suits images, attachments, exports, backups, and uploads. It is not the database: the database stores metadata, permissions, and business relationships, while object storage holds file bytes. Store bucket, key, content type, size, owner, visibility, and deletion state in the data model.

- [MinIO](https://min.io/): S3-compatible self-hosted object storage for files, images, backups, and private deployments. You manage capacity, access, backups, and upgrades.

- [SeaweedFS](https://github.com/seaweedfs/seaweedfs): Distributed storage for object, filesystem, and many-small-file workloads. It is infrastructure, not a simple upload plugin.

- [Garage](https://garagehq.deuxfleurs.fr/): Open-source distributed object storage for self-hosted and small infrastructure environments. Verify S3 compatibility, backup, and recovery.

- [Rclone](https://rclone.org/): Synchronizes, copies, and migrates files between local and cloud storage. It is an operations and migration tool, not application permission control.

- [Restic](https://restic.net/): Encrypted, deduplicated open-source backup tool for files, servers, and object-storage data. Practice restores regularly.

Object-storage platforms may be compared by capability but are not linked: Amazon S3, Cloudflare R2, Google Cloud Storage, Azure Blob Storage, Backblaze B2, Wasabi, and DigitalOcean Spaces.

## 11.2 Uploads, Resumability, and Frontend Experience

Large files, mobile networks, closed browsers, duplicates, permission checks, progress, and retries all affect uploads. Simple uploads work for small early files; videos, archives, assets, and customer documents need resumability and server validation.

- [tus protocol](https://tus.io/protocols/resumable-upload): HTTP resumable-upload protocol for large files and unstable networks. It does not handle business authorization, scanning, or processing.

- [tusd](https://tus.github.io/tusd/): Reference tus server supporting disk, S3, Azure Blob, and Google Cloud Storage with hooks. Define authentication, validation, and post-processing in hooks.

- [Uppy](https://uppy.io/): Frontend upload tool with progress, retries, remote sources, camera, image editing, and tus. Backend storage, permissions, and security remain necessary.

- [Uppy core documentation](https://uppy.io/docs/uppy/): Explains file state, progress, retries, and events. Understand the lifecycle so frontend success matches backend state.

- [FilePond](https://pqina.nl/filepond/): Frontend upload component for images, attachments, and forms with drag-and-drop, preview, and progress. Complex resumability still depends on plugins and server design.

- [Dropzone](https://www.dropzone.dev/): Classic drag-and-drop upload library for simple interfaces. It does not solve signed URLs, permissions, or large-file recovery.

Upload and file-processing platforms may be compared by capability but are not linked: UploadThing, Filestack, Uploadcare, and Transloadit.

## 11.3 Image Processing and Media Conversion

Uploaded originals often need thumbnails, size limits, format conversion, compression, cropping, and EXIF handling. Do not send unvalidated external URLs to an image proxy; SSRF, resource abuse, and cache poisoning are possible.

- [imgproxy](https://docs.imgproxy.net/usage/processing): URL-based image resizing, cropping, format conversion, and caching. Configure signatures and source restrictions.

- [Thumbor](https://github.com/thumbor/thumbor): Open-source image service for resizing, cropping, filters, and smart processing. Restrict sources and parameters.

- [Sharp](https://sharp.pixelplumbing.com/): Node.js image library for thumbnails, compression, and format conversion in jobs or serverless functions. Watch memory, CPU, and concurrency.

- [ImageMagick](https://imagemagick.org/): Mature image conversion tool for scripts and batch work. Isolate user-upload processing because image tools have a history of security issues.

- [FFmpeg](https://ffmpeg.org/): Audio/video conversion, frame extraction, compression, audio extraction, and previews. Run expensive work in a background queue.

- [MediaCMS](https://github.com/mediacms-io/mediacms): Open-source media CMS for video, audio, and image publishing. It is a full media application rather than a simple uploader.

Media platforms may be compared by capability but are not linked: Cloudinary, Mux, ImageKit, Bunny Stream, Cloudflare Images, and Amazon IVS.

## 11.4 CDN, Caching, and Delivery

CDNs bring files closer to users and reduce origin load, but can serve incorrect, expired, or unauthorized content. Public static files suit long caching; invoices, contracts, and private downloads need signed URLs, short-lived links, or application authorization.

- [RFC 9111 HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111): HTTP cache semantics for Cache-Control, ETag, Age, and validation.

- [MDN HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching): Practical browser and shared-cache guidance. Public and private resources need different rules.

- [Varnish Cache](https://varnish-cache.org/): HTTP acceleration and reverse-proxy cache for high-traffic sites and custom cache rules. Hosted CDN is often simpler for small projects.

- [Nginx caching](https://docs.nginx.com/nginx/admin-guide/content-cache/content-caching/): Reverse-proxy caching for self-hosted static resources or API responses. Be cautious with user isolation and dynamic content.

- [Caddy](https://caddyserver.com/): Web server and reverse proxy with convenient HTTPS. It can front files, but storage, authorization, and CDN design remain separate.

CDN and edge platforms may be compared by capability but are not linked: Cloudflare, Fastly, Akamai, Bunny CDN, Amazon CloudFront, Google Cloud CDN, and Azure Front Door.

## 11.5 Digital Delivery and Access Control

When the product sells files, templates, courses, reports, code packages, or assets, download permission is core business logic. Model expiration, refunds, purchase-to-version mapping, forwarding risk, and download records. Never place paid digital goods at public URLs hidden only by the page.

- Signed URLs provide short-lived private downloads; keep expiry and scope short because leaked URLs work until expiry.

- Versioned files suit templates, reports, software, and evolving digital goods; maintain versions, change records, and old-version access.

- Watermarks and download logs help trace misuse but cannot stop screenshots or forwarding.

- Malware scanning suits uploaded files and attachments; store scan results as file state rather than silently failing.

Digital-delivery platforms may be compared by capability but are not linked: Gumroad, Lemon Squeezy, Shopify Digital Products, SendOwl, and Podia.

## 11.6 Selection Order

Start with hosted object storage or self-hosted MinIO and store file metadata and permissions in the database. Add tus, tusd, or Uppy for large files; imgproxy, Sharp, or Thumbor for many images; and FFmpeg, MediaCMS, or a hosted media platform for video. Add a CDN after traffic and geography justify it, not before private-file authorization is designed.
