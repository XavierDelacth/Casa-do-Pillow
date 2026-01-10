   // Configuração da cena
        const scene = new THREE.Scene();
        scene.background = new THREE.Color(0xdce1c8); // Cor do céu
        scene.fog = new THREE.Fog(0xdce1c8, 50, 200);

        // Configuração da câmara - perspetiva tipo isométrica
        const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 1000);
        camera.position.set(25, 20, 35);
        camera.lookAt(0, 5, 0);

        // Configuração do renderizador
        const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
        renderer.setSize(window.innerWidth, window.innerHeight);
        renderer.setPixelRatio(window.devicePixelRatio);
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        renderer.outputEncoding = THREE.sRGBEncoding;
        renderer.toneMapping = THREE.ACESFilmicToneMapping;
        renderer.toneMappingExposure = 1.2;

        document.getElementById('canvas-container').appendChild(renderer.domElement);

        // Configuração da iluminação
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
        scene.add(ambientLight);

        const directionalLight = new THREE.DirectionalLight(0xfff5e6, 1.2);
        directionalLight.position.set(30, 40, 20);
        directionalLight.castShadow = true;
        directionalLight.shadow.mapSize.width = 2048;
        directionalLight.shadow.mapSize.height = 2048;
        directionalLight.shadow.camera.near = 0.5;
        directionalLight.shadow.camera.far = 100;
        directionalLight.shadow.camera.left = -30;
        directionalLight.shadow.camera.right = 30;
        directionalLight.shadow.camera.top = 30;
        directionalLight.shadow.camera.bottom = -30;
        directionalLight.shadow.bias = -0.001;
        scene.add(directionalLight);

        // Luz de preenchimento suave
        const fillLight = new THREE.DirectionalLight(0x87ceeb, 0.3);
        fillLight.position.set(-20, 15, -10);
        scene.add(fillLight);

        // Chão
        const groundGeometry = new THREE.PlaneGeometry(100, 100);
        const groundMaterial = new THREE.MeshStandardMaterial({ 
            color: 0xc8d2b4,
            roughness: 0.9,
            metalness: 0.1
        });
        const ground = new THREE.Mesh(groundGeometry, groundMaterial);
        ground.rotation.x = -Math.PI / 2;
        ground.receiveShadow = true;
        scene.add(ground);

        // Área de relva
        const grassGeometry = new THREE.PlaneGeometry(100, 100);
        const grassMaterial = new THREE.MeshStandardMaterial({ 
            color: 0x8cbe78,
            roughness: 0.95,
            metalness: 0.05
        });
        const grass = new THREE.Mesh(grassGeometry, grassMaterial);
        grass.rotation.x = -Math.PI / 2;
        grass.position.y = 0.01;
        grass.receiveShadow = true;
        scene.add(grass);

        // Grupo da casa
        const house = new THREE.Group();

        // Materiais
        const wallFrontMaterial = new THREE.MeshStandardMaterial({ 
            color: 0x879691,
            roughness: 0.7,
            metalness: 0.2
        });

        const wallSideMaterial = new THREE.MeshStandardMaterial({ 
            color: 0x64736e,
            roughness: 0.75,
            metalness: 0.2
        });

        const roofMaterial = new THREE.MeshStandardMaterial({ 
            color: 0x5a5f73,
            roughness: 0.6,
            metalness: 0.3
        });

        const doorMaterial = new THREE.MeshStandardMaterial({ 
            color: 0x3c414b,
            roughness: 0.5,
            metalness: 0.1
        });

        const windowGlassMaterial = new THREE.MeshStandardMaterial({ 
            color: 0xfffad2,
            roughness: 0.1,
            metalness: 0.8,
            emissive: 0xfffad2,
            emissiveIntensity: 0.3
        });

        const windowFrameMaterial = new THREE.MeshStandardMaterial({ 
            color: 0xd2aa5a,
            roughness: 0.4,
            metalness: 0.6
        });

        // Corpo principal da casa
        const houseWidth = 12;
        const houseHeight = 8;
        const houseDepth = 10;

        // Parede frontal
        const frontWallGeometry = new THREE.BoxGeometry(houseWidth, houseHeight, 0.3);
        const frontWall = new THREE.Mesh(frontWallGeometry, wallFrontMaterial);
        frontWall.position.set(0, houseHeight / 2, houseDepth / 2);
        frontWall.castShadow = true;
        frontWall.receiveShadow = true;
        house.add(frontWall);

        // Paredes laterais
        const sideWallGeometry = new THREE.BoxGeometry(houseDepth, houseHeight, 0.3);
        const leftWall = new THREE.Mesh(sideWallGeometry, wallSideMaterial);
        leftWall.rotation.y = Math.PI / 2;
        leftWall.position.set(-houseWidth / 2, houseHeight / 2, 0);
        leftWall.castShadow = true;
        leftWall.receiveShadow = true;
        house.add(leftWall);

        const rightWall = new THREE.Mesh(sideWallGeometry, wallSideMaterial);
        rightWall.rotation.y = Math.PI / 2;
        rightWall.position.set(houseWidth / 2, houseHeight / 2, 0);
        rightWall.castShadow = true;
        rightWall.receiveShadow = true;
        house.add(rightWall);

        // Parede traseira
        const backWall = new THREE.Mesh(frontWallGeometry, wallSideMaterial);
        backWall.position.set(0, houseHeight / 2, -houseDepth / 2);
        backWall.castShadow = true;
        backWall.receiveShadow = true;
        house.add(backWall);

        // Telhado plano com beirado
        const roofThickness = 0.4;
        const roofOverhang = 0.8;
        const roofGeometry = new THREE.BoxGeometry(
            houseWidth + roofOverhang * 2, 
            roofThickness, 
            houseDepth + roofOverhang * 2
        );
        const roof = new THREE.Mesh(roofGeometry, roofMaterial);
        roof.position.set(0, houseHeight + roofThickness / 2, 0);
        roof.castShadow = true;
        roof.receiveShadow = true;
        house.add(roof);

        // Chaminé
        const chimneyWidth = 1.2;
        const chimneyHeight = 4;
        const chimneyDepth = 1;

        const chimneyMaterial = new THREE.MeshStandardMaterial({ 
            color: 0x737885,
            roughness: 0.65,
            metalness: 0.25
        });

        const chimneyGeometry = new THREE.BoxGeometry(chimneyWidth, chimneyHeight, chimneyDepth);
        const chimney = new THREE.Mesh(chimneyGeometry, chimneyMaterial);
        chimney.position.set(houseWidth / 3, houseHeight + roofThickness + chimneyHeight / 2, -houseDepth / 4);
        chimney.castShadow = true;
        chimney.receiveShadow = true;
        house.add(chimney);

        // Tampa da chaminé
        const capGeometry = new THREE.BoxGeometry(chimneyWidth + 0.3, 0.3, chimneyDepth + 0.3);
        const cap = new THREE.Mesh(capGeometry, roofMaterial);
        cap.position.set(
            houseWidth / 3, 
            houseHeight + roofThickness + chimneyHeight + 0.15, 
            -houseDepth / 4
        );
        cap.castShadow = true;
        house.add(cap);

        // Porta
        const doorWidth = 2;
        const doorHeight = 3.5;
        const doorDepth = 0.2;
        const doorGeometry = new THREE.BoxGeometry(doorWidth, doorHeight, doorDepth);
        const door = new THREE.Mesh(doorGeometry, doorMaterial);
        door.position.set(-houseWidth / 4, doorHeight / 2, houseDepth / 2 + 0.15);
        door.castShadow = true;
        house.add(door);

        // Puxador da porta
        const handleGeometry = new THREE.SphereGeometry(0.1, 16, 16);
        const handleMaterial = new THREE.MeshStandardMaterial({ 
            color: 0xc8a050,
            roughness: 0.2,
            metalness: 0.9
        });
        const handle = new THREE.Mesh(handleGeometry, handleMaterial);
        handle.position.set(-houseWidth / 4 + doorWidth / 2 - 0.3, doorHeight / 2, houseDepth / 2 + 0.3);
        house.add(handle);

        // Função para criar janelas
        function createWindow(x, y, z) {
            const windowGroup = new THREE.Group();
            
            const windowWidth = 1.8;
            const windowHeight = 1.6;
            const frameThickness = 0.1;

            // Moldura
            const frameGeometry = new THREE.BoxGeometry(
                windowWidth + frameThickness * 2, 
                windowHeight + frameThickness * 2, 
                0.15
            );
            const frame = new THREE.Mesh(frameGeometry, windowFrameMaterial);
            frame.castShadow = true;
            windowGroup.add(frame);

            // Vidro
            const glassGeometry = new THREE.BoxGeometry(windowWidth, windowHeight, 0.05);
            const glass = new THREE.Mesh(glassGeometry, windowGlassMaterial);
            glass.position.z = 0.05;
            windowGroup.add(glass);

            // Divisória vertical
            const dividerVGeometry = new THREE.BoxGeometry(0.08, windowHeight, 0.1);
            const dividerV = new THREE.Mesh(dividerVGeometry, windowFrameMaterial);
            dividerV.position.z = 0.05;
            windowGroup.add(dividerV);

            // Divisória horizontal
            const dividerHGeometry = new THREE.BoxGeometry(windowWidth, 0.08, 0.1);
            const dividerH = new THREE.Mesh(dividerHGeometry, windowFrameMaterial);
            dividerH.position.z = 0.05;
            windowGroup.add(dividerH);

            windowGroup.position.set(x, y, z);
            return windowGroup;
        }

        // Adicionar 4 janelas à parede frontal
        const windowY1 = houseHeight * 0.65;
        const windowY2 = houseHeight * 0.30;

        house.add(createWindow(-houseWidth / 3.5, windowY1, houseDepth / 2 + 0.15));
        house.add(createWindow(houseWidth / 3, windowY1, houseDepth / 2 + 0.15));
        house.add(createWindow(houseWidth / 4, windowY2, houseDepth / 2 + 0.15));
        house.add(createWindow(houseWidth / 2.2, windowY2, houseDepth / 2 + 0.15));

        scene.add(house);

        // Árvores
        function createTree(x, z, scale = 1) {
            const treeGroup = new THREE.Group();

            // Tronco
            const trunkGeometry = new THREE.CylinderGeometry(0.3 * scale, 0.4 * scale, 3 * scale, 8);
            const trunkMaterial = new THREE.MeshStandardMaterial({ 
                color: 0x644632,
                roughness: 0.9,
                metalness: 0.1
            });
            const trunk = new THREE.Mesh(trunkGeometry, trunkMaterial);
            trunk.position.y = 1.5 * scale;
            trunk.castShadow = true;
            treeGroup.add(trunk);

            // Camadas de folhagem
            const foliageMaterial = new THREE.MeshStandardMaterial({ 
                color: 0x4baf5f,
                roughness: 0.8,
                metalness: 0.1
            });

            const foliageGeometry1 = new THREE.SphereGeometry(2 * scale, 16, 16);
            const foliage1 = new THREE.Mesh(foliageGeometry1, foliageMaterial);
            foliage1.position.y = 3.5 * scale;
            foliage1.castShadow = true;
            treeGroup.add(foliage1);

            const foliageGeometry2 = new THREE.SphereGeometry(1.5 * scale, 16, 16);
            const foliage2 = new THREE.Mesh(foliageGeometry2, foliageMaterial);
            foliage2.position.y = 5 * scale;
            foliage2.castShadow = true;
            treeGroup.add(foliage2);

            treeGroup.position.set(x, 0, z);
            return treeGroup;
        }

        scene.add(createTree(-18, 5, 1.2));
        scene.add(createTree(18, 3, 1.1));
        scene.add(createTree(-15, -12, 0.9));

        // Arbustos
        function createBush(x, z, scale = 1) {
            const bushGeometry = new THREE.SphereGeometry(1.2 * scale, 12, 12);
            const bushMaterial = new THREE.MeshStandardMaterial({ 
                color: 0x9bc887,
                roughness: 0.85,
                metalness: 0.1
            });
            const bush = new THREE.Mesh(bushGeometry, bushMaterial);
            bush.scale.set(1, 0.8, 1);
            bush.position.set(x, 0.5 * scale, z);
            bush.castShadow = true;
            bush.receiveShadow = true;
            return bush;
        }

        scene.add(createBush(-8, 7, 1));
        scene.add(createBush(10, 7, 1.1));
        scene.add(createBush(-3, -8, 0.8));

        // Controlos do rato
        let isDragging = false;
        let previousMousePosition = { x: 0, y: 0 };
        let rotationVelocity = { x: 0, y: 0 };

        renderer.domElement.addEventListener('mousedown', (e) => {
            isDragging = true;
            previousMousePosition = { x: e.clientX, y: e.clientY };
        });

        renderer.domElement.addEventListener('mousemove', (e) => {
            if (isDragging) {
                const deltaX = e.clientX - previousMousePosition.x;
                const deltaY = e.clientY - previousMousePosition.y;

                rotationVelocity.y = deltaX * 0.005;
                rotationVelocity.x = deltaY * 0.005;

                previousMousePosition = { x: e.clientX, y: e.clientY };
            }
        });

        renderer.domElement.addEventListener('mouseup', () => {
            isDragging = false;
        });

        // Controlo de zoom
        renderer.domElement.addEventListener('wheel', (e) => {
            e.preventDefault();
            const zoomSpeed = 0.1;
            const direction = e.deltaY > 0 ? 1 : -1;
            
            camera.position.multiplyScalar(1 + direction * zoomSpeed);
            camera.lookAt(0, 5, 0);
        });

        // Controlos dos botões
        const initialCameraPosition = camera.position.clone();
        let shadowsEnabled = true;
        let wireframeMode = false;

        document.getElementById('resetBtn').addEventListener('click', () => {
            camera.position.copy(initialCameraPosition);
            camera.lookAt(0, 5, 0);
            rotationVelocity = { x: 0, y: 0 };
        });

        document.getElementById('toggleShadowsBtn').addEventListener('click', () => {
            shadowsEnabled = !shadowsEnabled;
            renderer.shadowMap.enabled = shadowsEnabled;
        });

        document.getElementById('toggleWireframeBtn').addEventListener('click', () => {
            wireframeMode = !wireframeMode;
            scene.traverse((child) => {
                if (child.isMesh && child.material) {
                    child.material.wireframe = wireframeMode;
                }
            });
        });

        // Ciclo de animação
        function animate() {
            requestAnimationFrame(animate);

            // Aplicar rotação com amortecimento
            if (!isDragging) {
                rotationVelocity.x *= 0.95;
                rotationVelocity.y *= 0.95;
            }

            // Rodar câmara em torno da cena
            const distance = camera.position.length();
            const phi = Math.atan2(camera.position.z, camera.position.x);
            const theta = Math.acos(camera.position.y / distance);

            const newPhi = phi + rotationVelocity.y;
            const newTheta = Math.max(0.1, Math.min(Math.PI - 0.1, theta + rotationVelocity.x));

            camera.position.x = distance * Math.sin(newTheta) * Math.cos(newPhi);
            camera.position.y = distance * Math.cos(newTheta);
            camera.position.z = distance * Math.sin(newTheta) * Math.sin(newPhi);
            camera.lookAt(0, 5, 0);

            renderer.render(scene, camera);
        }

        // Gestor de redimensionamento da janela
        window.addEventListener('resize', () => {
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        });

        // Ocultar ecrã de carregamento e iniciar animação
        document.getElementById('loading').style.display = 'none';
        animate();