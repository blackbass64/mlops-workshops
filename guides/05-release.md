# Module 5 · Release

**Question.** The image is built and pushed. Who can reach the new version?

## Predict

You will run the service in a container that listens on port 8080. Write down which of these addresses answers from your laptop: `127.0.0.1:8080`, `127.0.0.1:8081`, and port 8080 from your neighbour's laptop.

## Run

This part needs Docker. Without it, read the commands and continue at **Compare**.

```bash
docker build -t c17-workshop:local .
docker run --rm -p 127.0.0.1:8080:8080 c17-workshop:local
```

In a second terminal:

```bash
curl -i http://127.0.0.1:8080/score -H "Content-Type: application/json" -d '{"contract":"monthly","tenure_months":2}'
```

On Windows PowerShell, use `curl.exe` and write the body as `"{\"contract\":\"monthly\",\"tenure_months\":2}"`. You can also open http://127.0.0.1:8080/docs.

Then repeat the request on port 8081.

## Compare

- Port 8080 returns 200 with score 0.9723 and version `replay-v1`.
- Port 8081 fails to connect. Nothing is mapped to it.
- Your neighbour cannot reach your container. It is bound to `127.0.0.1`.

A running container is not a reachable service, and a pushed image is not a release.

Stop the container with `Ctrl+C`, then remove the image:

```bash
docker image rm c17-workshop:local
```

## Discuss

The cloud release is a paper exercise. No account is needed.

```text
Registry         image copied, digest D2
Service          revision R2 uses D2, traffic R1 100%, R2 0%
call center → service  200 replay-v0
tester → R2      403
tester → R2      200 replay-v1 0.9723   (after access is corrected)
```

- Which line shows that somebody tested the new version?
- Traffic is still 100% on R1. What has changed for May?
